# Cơ chế lưu trữ dữ liệu

Tài liệu này giải thích hệ thống lưu tin nhắn Discord và truy xuất lại chúng để AI trả lời.

---

## 1. Tại sao cần 2 database?

Hệ thống dùng **SQLite** và **ChromaDB** song song, mỗi cái giải quyết một bài toán khác nhau:

| | SQLite (`data/messages.db`) | ChromaDB (`data/chroma_db/`) |
|---|---|---|
| **Lưu gì** | MỌI tin nhắn | Chỉ tin "đáng giá" đã lọc |
| **Lưu dạng** | Text + metadata | Vector 3072 chiều + text + metadata |
| **Tìm kiếm** | Theo từ khoá (khớp chữ) | Theo ngữ nghĩa (khớp ý) |
| **Phục vụ** | Lệnh `/tool_search` | Câu hỏi thường của user |
| **Chi phí** | Miễn phí, tức thì | Tốn 1 lần gọi Gemini API mỗi tin |

**Lý do tách:** nếu embed mọi tin thì vừa tốn quota Gemini cho những tin vô nghĩa ("hi", "ok", "đã xem"), vừa làm nhiễu kết quả tìm kiếm. Nhưng nếu vứt bỏ hẳn tin không embed thì mất dữ liệu. Giải pháp: **SQLite giữ tất cả làm bản gốc, ChromaDB chỉ chứa phần tinh tuý để tìm nhanh và chính xác.**

---

## 2. Luồng dữ liệu tổng quát

```
                    Discord Gateway (nguồn nạp tin DUY NHẤT)
                                  │
                                  ▼
                    bot/client.py  on_message()
                                  │
                                  ▼
                 rag/message_indexer.py  MessageIndexer.ingest()
                                  │
              ┌───────────────────┴───────────────────┐
              │                                       │
              ▼                                       ▼
   ① LƯU vào SQLite                        ② LỌC: should_embed()?
      (luôn luôn, mọi tin)                            │
              │                              ┌────────┴────────┐
              │                            KHÔNG              CÓ
              │                              │                 │
              │                           dừng lại             ▼
              │                                        ③ Tạo embedding
              │                                          (Gemini API)
              │                                                │
              │                                                ▼
              │                                        ④ LƯU vào ChromaDB
              │                                                │
              │                                                ▼
              │                                        ⑤ đánh dấu embedded=1
              ▼                                                ▼
    ┌──────────────────┐                          ┌────────────────────┐
    │  data/messages.db│                          │  data/chroma_db/   │
    └────────┬─────────┘                          └─────────┬──────────┘
             │                                              │
             │  /tool_search                    câu hỏi thường │
             │  (mọi kênh)                    (kênh chính thức)│
             ▼                                              ▼
      KeywordSearchTool                          MessageSearchTool
             └──────────────────┬───────────────────────────┘
                                ▼
                      AgentController → Gemini → câu trả lời
```

**Điểm quan trọng:** chỉ bot Discord nạp tin. Web (`api/server.py`) **chỉ đọc**, không ghi.

---

## 3. SQLite — kho bản gốc

**File:** `data/messages.db` · **Code:** [`storage/message_store.py`](storage/message_store.py)

### Cấu trúc bảng `messages`

| Cột | Kiểu | Ý nghĩa |
|---|---|---|
| `message_id` | TEXT **PK** | ID tin nhắn Discord — khoá chính, dùng để chống trùng |
| `channel` | TEXT | Tên kênh (vd `thong-bao-chinh-thuc`) |
| `author` | TEXT | Tên hiển thị người gửi |
| `timestamp` | TEXT | Thời điểm gửi, dạng ISO (UTC) |
| `content` | TEXT | Nội dung đầy đủ của tin nhắn |
| `reply_to` | TEXT | ID tin được reply (rỗng nếu không reply) |
| `edited` | INTEGER | 0/1 — tin đã bị sửa chưa |
| `embedded` | INTEGER | 0/1 — **tin này đã vào ChromaDB chưa** |

Có index trên `channel` và `timestamp` để lọc nhanh.

### Hai đặc điểm kỹ thuật cần biết

**a) Chống trùng bằng `INSERT OR IGNORE`**

`message_id` là khoá chính, nên nạp lại cùng một tin sẽ bị bỏ qua thay vì tạo bản sao:

```python
is_new = store.add_message(message_id="123", ...)
# lần 1 → True  (đã lưu)
# lần 2 → False (đã tồn tại, bỏ qua)
```

Điều này khiến việc **backfill an toàn khi chạy lại nhiều lần** — mỗi lần bot khởi động lại, nó quét lại lịch sử kênh nhưng không nhân đôi dữ liệu, và cũng không embed lại (tránh đốt quota Gemini vô ích).

**b) Bật chế độ WAL**

```sql
PRAGMA journal_mode=WAL
```

Bot (ghi) và web API (đọc) là **2 tiến trình riêng biệt** cùng mở một file DB. WAL cho phép đọc song song trong khi đang ghi, không bị khoá file.

### Tìm kiếm từ khoá hoạt động thế nào

`keyword_search()` tách câu hỏi thành các từ, rồi đếm số từ khớp trong mỗi tin:

```
điểm số = số từ khoá trùng
xếp hạng = (điểm số ↓, thời gian ↓)
```

⚠️ **So khớp theo TỪ, không theo chuỗi con.** Nếu dùng chuỗi con thì `"tu"` sẽ khớp nhầm bên trong `"tuan"`, `"co"` khớp trong `"cong"` — gây nhiễu nặng. Cả câu hỏi lẫn nội dung tin đều được tách từ rồi giao tập hợp.

---

## 4. Bộ lọc — quyết định tin nào được embed

**Code:** [`rag/message_filter.py`](rag/message_filter.py)

Hàm `should_embed(content, channel)` chạy theo thứ tự:

```
1. Nội dung rỗng?                          → LOẠI
2. Là tin xã giao? (hi/hello/thanks/ok)    → LOẠI
3. Có tag [Thông báo] hoặc [Update]?       → NHẬN  ◄── ưu tiên cao nhất
4. Ngắn hơn 25 ký tự?                      → LOẠI
5. Thuộc kênh chính thức?                  → NHẬN
6. Còn lại                                 → LOẠI
```

### Vì sao bước 3 đứng TRƯỚC bước 4?

Vì người viết đã **chủ động đánh dấu** đây là thông báo. Tin `[Thông báo] Nghỉ lễ 2 ngày` chỉ 26 ký tự nhưng rõ ràng quan trọng — nếu kiểm tra độ dài trước thì nó bị loại oan.

### Nhận diện tin rác dùng lại FAQ

Bước 2 gọi `match_faq()` từ [`agent/faq.py`](agent/faq.py) thay vì tự viết danh sách riêng. Lý do: danh sách "hi / hello / cảm ơn / thanks / bye..." đã tồn tại ở đó cho tính năng trả lời nhanh. Dùng chung một nguồn nghĩa là **sửa một chỗ, cả hai nơi cùng đúng**.

### Ví dụ cụ thể

| Nội dung | Kênh | Kết quả | Lý do |
|---|---|---|---|
| `hi` | thong-bao-chinh-thuc | ❌ | tin xã giao |
| `Lịch workshop dời sang 19:30 thứ Sáu` | thong-bao-chinh-thuc | ✅ | kênh chính thức + đủ dài |
| `Lịch workshop dời sang 19:30 thứ Sáu` | general | ❌ | kênh không chính thức |
| `[Thông báo] Nghỉ lễ 2 ngày` | general | ✅ | có tag, bỏ qua luật kênh |
| `ok em nhận` | tin-tuc-ai | ❌ | quá ngắn |

**Hệ quả thực tế:** tin ở kênh không chính thức **vẫn được lưu đầy đủ** trong SQLite, chỉ là AI không tự nhìn thấy khi trả lời câu hỏi thường. Muốn tra thì gõ `/tool_search <từ khoá>`.

---

## 5. ChromaDB — kho vector

**Thư mục:** `data/chroma_db/` · **Code:** [`rag/vector_store.py`](rag/vector_store.py)

### Hai collection tách biệt

| Collection | Nội dung | Ai dùng |
|---|---|---|
| `discord_messages` | Tin nhắn Discord | `MessageSearchTool` |
| `kute_collection` | File trong `data/documents/` | `DocumentTool` |

Tách ra để tin nhắn chat và tài liệu chính quy không lẫn vào nhau khi tìm kiếm.

### Mỗi bản ghi gồm

```python
{
  "id":        "<uuid4 tự sinh>",
  "embedding": [0.013, -0.284, ...],   # 3072 số thực
  "document":  "nội dung tin nhắn",
  "metadata": {
      "channel":    "thong-bao-chinh-thuc",
      "author":     "T067 - Nguyễn Hải Yến - 01604",
      "timestamp":  "2026-07-31T03:02:55.365000+00:00",
      "message_id": "1234567890",
      "reply_to":   "",
      "edited":     False,
  }
}
```

⚠️ **ChromaDB không chấp nhận `None` trong metadata** — chỉ nhận `str`, `int`, `float`, `bool`. Vì vậy `reply_to` khi không có giá trị phải chuyển thành chuỗi rỗng `""` chứ không để `None`, nếu không sẽ lỗi khi ghi.

### Model tạo embedding

```
gemini-embedding-001  →  vector 3072 chiều
```

⚠️ Model cũ `text-embedding-004` **đã bị Google gỡ khỏi API** (trả lỗi 404). Tên model được đưa ra biến môi trường `EMBEDDING_MODEL` để đổi được mà không phải sửa code.

---

## 6. Truy xuất — 2 đường khác nhau

### Đường A: câu hỏi thường → semantic search

```
"Buổi demo cuối khoá khi nào?"
        │
        ├─► tạo embedding cho câu hỏi
        ├─► ChromaDB tìm 5 vector gần nhất  (TOP_K_RESULTS)
        └─► trả về 5 tin liên quan nhất → đưa vào prompt Gemini
```

**Đây chính là điểm cải tiến so với cách cũ.** Trước đây toàn bộ nội dung kênh bị nhồi vào prompt; giờ dù kho có 20 hay 20.000 tin, prompt vẫn chỉ nhận 5 tin liên quan nhất.

Tìm theo *ngữ nghĩa* nghĩa là hỏi "khi nào thi cuối kỳ" vẫn khớp được tin viết "lịch kiểm tra học kỳ" dù không trùng một chữ nào.

**Độ tin cậy:**
```
confidence = trung bình(1 - khoảng cách vector), kẹp trong [0.01, 1.0]
```
Phải kẹp cận dưới vì `confidence = 0.0` là tín hiệu riêng báo "không tìm thấy gì" cho `AgentController`.

### Đường B: `/tool_search` → keyword search

```
"/tool_search Highlands giảm giá"
        │
        ├─► bỏ prefix "/tool_search"
        ├─► SQLite tìm từ khoá trên MỌI kênh (kể cả không chính thức)
        └─► trả 5 tin điểm cao nhất → đưa vào prompt Gemini
```

Lệnh này **bỏ qua Router**, đi thẳng vào tool — xử lý ở [`agent/controller.py`](agent/controller.py) bước 1.4, đặt trước bước FAQ để `/tool_search ping` đi tìm kiếm thật thay vì bị FAQ trả lời "Pong!".

---

## 7. Cấu hình

Đặt trong `.env` (xem mẫu ở `.env.example`):

| Biến | Mặc định | Ý nghĩa |
|---|---|---|
| `MESSAGE_DB_PATH` | `data/messages.db` | File SQLite |
| `CHROMA_DB_PATH` | `data/chroma_db` | Thư mục ChromaDB |
| `MESSAGE_COLLECTION_NAME` | `discord_messages` | Tên collection tin nhắn |
| `EMBEDDING_MODEL` | `gemini-embedding-001` | Model tạo vector |
| `MIN_EMBED_LENGTH` | `25` | Ngưỡng độ dài tối thiểu |
| `OFFICIAL_CHANNELS` | `thong-bao-chinh-thuc,tin-tuc-ai` | Kênh được embed |
| `EMBED_TAGS` | `[thông báo],[update]` | Tag vượt luật kênh |
| `TOP_K_RESULTS` | `5` | Số tin lấy ra mỗi lần tìm |

> ⚠️ `OFFICIAL_CHANNELS` phải khớp **chính xác** tên kênh trên Discord (kể cả dấu tiếng Việt). Sai tên thì bộ lọc **âm thầm bỏ qua mọi tin** mà không báo lỗi. Kiểm tra bằng log `Backfill #<tên kênh>: đã duyệt N tin` khi bot khởi động — nếu không thấy dòng nào thì tên kênh đang sai.

---

## 8. Cách kiểm tra dữ liệu thực tế

### Xem SQLite

```bash
sqlite3 data/messages.db
```
```sql
SELECT COUNT(*) FROM messages;                          -- tổng số tin
SELECT channel, COUNT(*) FROM messages GROUP BY channel; -- theo kênh
SELECT COUNT(*) FROM messages WHERE embedded = 1;        -- số tin đã embed
SELECT channel, author, substr(content,1,60) FROM messages ORDER BY timestamp DESC LIMIT 10;
```

### Xem ChromaDB

```python
from rag.message_indexer import MessageIndexer
idx = MessageIndexer()
print(idx.vector_store.get_stats())   # {'count': N, 'name': 'discord_messages'}
```

### Đối chiếu 2 kho

Số tin trong ChromaDB **luôn nhỏ hơn hoặc bằng** SQLite. Chênh lệch chính là số tin bị bộ lọc loại:

```sql
SELECT
  (SELECT COUNT(*) FROM messages)                  AS tong_tin,
  (SELECT COUNT(*) FROM messages WHERE embedded=1) AS da_embed;
```

Nếu `da_embed = 0` trong khi `tong_tin > 0` → bộ lọc đang loại hết. Nguyên nhân thường gặp: `OFFICIAL_CHANNELS` sai tên kênh, hoặc `GEMINI_API_KEY` hỏng khiến bước tạo embedding thất bại.

---

## 9. Lưu ý vận hành

**Không commit database lên git.** Cả 2 kho đều chứa nội dung tin nhắn thật của thành viên. Đã chặn sẵn trong `.gitignore`:
```
data/chroma_db/
data/messages.db
data/messages.db-wal
data/messages.db-shm
```

**Gọi API bị chặn (blocking) được đẩy sang thread riêng.** `EmbeddingManager` là API đồng bộ; nếu gọi thẳng trong `on_message` của Discord hay handler FastAPI thì sẽ chặn event loop, làm treo toàn bộ bot. Vì vậy mọi lời gọi đều bọc `asyncio.to_thread(...)`.

**Xoá kho làm lại từ đầu:**
```powershell
Remove-Item data\messages.db* -Force
Remove-Item data\chroma_db -Recurse -Force
```
Chạy lại `python main.py`, phần backfill sẽ nạp lại lịch sử các kênh chính thức.

---

## 10. Bản đồ file

| File | Vai trò |
|---|---|
| [`storage/message_store.py`](storage/message_store.py) | SQLite: schema, chống trùng, tìm từ khoá |
| [`rag/message_filter.py`](rag/message_filter.py) | Quyết định tin nào đáng embed |
| [`rag/message_indexer.py`](rag/message_indexer.py) | Nối SQLite + lọc + embedding + ChromaDB |
| [`rag/vector_store.py`](rag/vector_store.py) | Bọc ChromaDB |
| [`rag/embeddings.py`](rag/embeddings.py) | Gọi Gemini tạo vector |
| [`tools/message_search_tool.py`](tools/message_search_tool.py) | Semantic search (câu hỏi thường) |
| [`tools/keyword_search_tool.py`](tools/keyword_search_tool.py) | Keyword search (`/tool_search`) |
| [`bot/client.py`](bot/client.py) | Nạp tin: `on_message` + backfill |
| [`api/server.py`](api/server.py) | Web API — chỉ đọc kho |
