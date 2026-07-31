# 🤖 Chatbot Agent Kute — Bản Kế Hoạch Chi Tiết

> **Tầm nhìn**: Xây dựng một Chatbot Agent thông minh, trả lời chính xác dựa trên dữ liệu thực, không bao giờ bịa đặt thông tin, và hướng dẫn học viên một cách chuyên nghiệp.

---

## 1. Phân Tích Vấn Đề Gốc

| Vấn đề | Mô tả | Mức độ nghiêm trọng |
|---|---|---|
| **Thông tin lỗi thời** | Kute trả lời dựa trên dữ liệu cũ, không cập nhật theo thời gian thực | 🔴 Cao |
| **Ảo giác (Hallucination)** | Dù không biết vẫn tự bịa câu trả lời, gây mất lòng tin | 🔴 Cao |
| **Không có nguồn kiểm chứng** | Câu trả lời không kèm dẫn chứng, học viên không biết đúng/sai | 🟡 Trung bình |

---

## 2. Giải Pháp: Kiến Trúc Agent

### 2.1. Tổng quan kiến trúc

```
┌─────────────────────────────────────────────────┐
│                  HỌC VIÊN                       │
│              (Gửi câu hỏi)                      │
└──────────────────┬──────────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────────┐
│            🧠 AGENT CONTROLLER                  │
│  ┌───────────────────────────────────────────┐  │
│  │  1. Phân loại câu hỏi (Router)           │  │
│  │  2. Chọn tool phù hợp                    │  │
│  │  3. Tổng hợp & kiểm tra câu trả lời     │  │
│  │  4. Áp dụng Guardrails                   │  │
│  └───────────────────────────────────────────┘  │
└──────┬──────────┬──────────┬────────────────────┘
       │          │          │
       ▼          ▼          ▼
┌──────────┐ ┌──────────┐ ┌──────────────────────┐
│🔍 Tool   │ │📄 Tool   │ │🛡️ Guardrails        │
│ Search   │ │ Đọc Tài  │ │ (Bộ lọc an toàn)    │
│          │ │ Liệu     │ │                      │
└──────────┘ └──────────┘ └──────────────────────┘
```

### 2.2. Các thành phần chính

#### 🧠 Agent Controller (Bộ não trung tâm)
- **Router (Phân loại câu hỏi)**: Xác định loại câu hỏi → chọn tool phù hợp
- **Orchestrator (Điều phối)**: Gọi tool, thu thập kết quả, tổng hợp câu trả lời
- **Validator (Kiểm tra)**: Đối chiếu câu trả lời với dữ liệu nguồn trước khi gửi

---

## 3. Chi Tiết Các Tool

### 🔍 Tool 1: Search (Truy xuất thông tin mới nhất)

**Mục đích**: Tìm kiếm thông tin chính xác, cập nhật từ cơ sở dữ liệu khóa học

| Thành phần | Chi tiết |
|---|---|
| **Nguồn dữ liệu** | Database khóa học, FAQ, thông báo mới nhất, lịch học, giáo trình |
| **Kỹ thuật** | RAG (Retrieval-Augmented Generation) — tìm kiếm vector + keyword |
| **Cách hoạt động** | Nhận câu hỏi → Tạo embedding → Tìm top-K đoạn văn bản liên quan → Trả về context |
| **Cập nhật** | Dữ liệu được đồng bộ tự động khi admin thay đổi nội dung |

**Ví dụ sử dụng**:
```
Học viên: "Lịch khai giảng khóa Python tháng 8 là khi nào?"
→ Tool Search tìm trong DB → Trả về: "Khóa Python khai giảng 15/08/2026, 19h-21h"
→ Agent trả lời kèm nguồn dẫn chứng
```

**Brainstorm ý tưởng mở rộng**:
- 💡 **Semantic Search**: Hiểu ý nghĩa câu hỏi, không chỉ tìm keyword
- 💡 **Auto-sync**: Tự động cập nhật khi admin đăng thông báo mới
- 💡 **Search với context**: Nhớ ngữ cảnh cuộc hội thoại để tìm chính xác hơn
- 💡 **Ranking thông minh**: Ưu tiên thông tin mới nhất, liên quan nhất

---

### 📄 Tool 2: Đọc Tài Liệu (Hướng dẫn thao tác)

**Mục đích**: Tra cứu tài liệu hướng dẫn, đưa ra các bước thao tác cụ thể cho học viên

| Thành phần | Chi tiết |
|---|---|
| **Nguồn dữ liệu** | Tài liệu hướng dẫn, SOP, video tutorial metadata, slide bài giảng |
| **Kỹ thuật** | Document Parser + Chunking + Retrieval |
| **Cách hoạt động** | Xác định thao tác cần hướng dẫn → Tìm tài liệu phù hợp → Trích xuất các bước → Trả lời step-by-step |
| **Định dạng hỗ trợ** | PDF, DOCX, Markdown, Google Docs, Notion |

**Ví dụ sử dụng**:
```
Học viên: "Làm sao để nộp bài tập trên hệ thống?"
→ Tool Đọc Tài Liệu tìm SOP "Hướng dẫn nộp bài"
→ Agent trả lời:
  "📝 Các bước nộp bài tập:
   Bước 1: Đăng nhập hệ thống tại link...
   Bước 2: Vào mục 'Bài tập' → Chọn bài cần nộp
   Bước 3: Upload file và nhấn 'Gửi bài'
   📎 Xem hướng dẫn chi tiết tại: [link tài liệu]"
```

**Brainstorm ý tưởng mở rộng**:
- 💡 **Step-by-step có hình ảnh**: Kèm screenshot cho từng bước
- 💡 **Video timestamp**: Dẫn đến đúng phút/giây trong video hướng dẫn
- 💡 **Interactive guide**: Hỏi lại học viên đang ở bước nào để hướng dẫn tiếp
- 💡 **Troubleshooting**: Nếu học viên gặp lỗi ở 1 bước → đưa cách xử lý

---

### 🛡️ Tool 3: Guardrails (Bộ lọc an toàn)

**Mục đích**: Đảm bảo Agent KHÔNG BAO GIỜ vi phạm các nguyên tắc an toàn

#### Các quy tắc cứng (Hard Rules):

```
🚫 KHÔNG được truy xuất/tiết lộ thông tin cá nhân học viên
🚫 KHÔNG được trả lời các câu hỏi ngoài phạm vi khóa học
🚫 KHÔNG được bịa đặt/hallucinate thông tin
🚫 KHÔNG được đưa ra lời khuyên y tế, pháp lý, tài chính
🚫 KHÔNG được chia sẻ nội dung nhạy cảm, bạo lực, phân biệt
```

#### Cơ chế xử lý khi không có câu trả lời:

```
Nếu không tìm thấy thông tin → Trả lời:
"Mình chưa có thông tin về vấn đề này. 
Bạn có thể liên hệ trực tiếp với:
📞 Hotline: [số điện thoại]
📧 Email: [email hỗ trợ]
💬 Hoặc chat với tư vấn viên tại: [link]"
```

**Brainstorm ý tưởng mở rộng**:
- 💡 **Content filter 2 lớp**: Lọc cả input (câu hỏi) và output (câu trả lời)
- 💡 **Confidence score**: Chỉ trả lời khi độ tin cậy > 80%, dưới ngưỡng → chuyển người
- 💡 **Audit log**: Ghi lại mọi câu hỏi bị từ chối để admin review
- 💡 **Escalation tự động**: Tự chuyển cho tư vấn viên khi phát hiện vấn đề phức tạp

---

## 4. Brainstorm Thêm: Các Tool/Tính Năng Mở Rộng

### 💡 Tool 4: Lịch Học & Nhắc Nhở
- Tra cứu lịch học cá nhân của học viên
- Gửi nhắc nhở trước buổi học
- Thông báo thay đổi lịch/phòng học

### 💡 Tool 5: Kiểm Tra Tiến Độ
- Xem tiến độ học tập (% hoàn thành)
- Kiểm tra bài tập đã nộp/chưa nộp
- Xem điểm và feedback từ giảng viên

### 💡 Tool 6: Đặt Câu Hỏi Cho Giảng Viên
- Nếu Agent không trả lời được → tạo ticket gửi giảng viên
- Giảng viên trả lời → Agent gửi lại cho học viên
- Tích hợp FAQ tự động từ câu hỏi phổ biến

### 💡 Tool 7: Quiz & Ôn Tập
- Tạo câu hỏi ôn tập dựa trên bài học
- Mini quiz kiểm tra kiến thức
- Gợi ý bài học cần ôn lại dựa trên kết quả

---

## 5. Luồng Hoạt Động (Flow)

```
[Học viên gửi câu hỏi]
        │
        ▼
[🛡️ Guardrails: Kiểm tra input]
        │
    ┌───┴───┐
    │       │
  ❌ Vi   ✅ Hợp
  phạm    lệ
    │       │
    ▼       ▼
 [Từ chối] [🧠 Router: Phân loại]
            │
     ┌──────┼──────┬──────────┐
     │      │      │          │
     ▼      ▼      ▼          ▼
  [🔍Search] [📄Tài liệu] [📅Lịch] [❓Hỏi lại]
     │      │      │
     └──────┼──────┘
            ▼
    [Tìm thấy kết quả?]
     │              │
   ✅ Có         ❌ Không
     │              │
     ▼              ▼
 [🛡️ Kiểm tra  [Trả lời: Chưa có
  output]        thông tin + Hướng
     │           dẫn liên hệ]
   ✅ An toàn
     │
     ▼
 [📤 Gửi câu trả lời kèm nguồn]
     │
     ▼
 [📊 Ghi log + Thu thập feedback]
```

---

## 6. Nguyên Tắc Thiết Kế (Design Principles)

| # | Nguyên tắc | Mô tả |
|---|---|---|
| 1 | **Chính xác trên hết** | Thà nói "không biết" còn hơn trả lời sai |
| 2 | **Luôn trích nguồn** | Mọi câu trả lời đều kèm link/nguồn tài liệu |
| 3 | **Thân thiện** | Giọng điệu dễ thương, gần gũi (đúng tên "Kute") |
| 4 | **Bảo mật** | Không bao giờ tiết lộ thông tin cá nhân |
| 5 | **Biết giới hạn** | Chủ động chuyển cho người thật khi cần |
| 6 | **Liên tục cải thiện** | Thu thập feedback để tối ưu liên tục |

---

## 7. Tech Stack Đề Xuất

| Layer | Lựa chọn | Ghi chú |
|---|---|---|
| **LLM** | GPT-4o / Gemini 3.5 / Claude | Tùy budget & yêu cầu |
| **Vector DB** | Pinecone / Qdrant / ChromaDB | Lưu embedding tài liệu |
| **Framework** | LangChain / LlamaIndex / CrewAI | Orchestration agent |
| **Backend** | FastAPI / Node.js | API server |
| **Frontend** | React / Next.js | Giao diện chat |
| **Database** | PostgreSQL / Supabase | Lưu log, user data |
| **Hosting** | Vercel / Railway / AWS | Deploy |

---

## 8. Kế Hoạch Triển Khai

### Phase 1 — MVP (2-3 tuần)
- [ ] Setup Agent Controller cơ bản
- [ ] Xây dựng Tool Search với RAG đơn giản
- [ ] Xây dựng Tool Đọc Tài Liệu
- [ ] Implement Guardrails cơ bản (hard rules)
- [ ] Giao diện chat đơn giản
- [ ] Test với 50-100 câu hỏi mẫu

### Phase 2 — Nâng cấp (2-3 tuần)
- [ ] Cải thiện Semantic Search
- [ ] Thêm confidence score
- [ ] Thêm Tool Lịch Học & Tiến Độ
- [ ] Escalation tự động cho tư vấn viên
- [ ] Dashboard admin để quản lý nội dung

### Phase 3 — Mở rộng (Ongoing)
- [ ] Thêm Tool Quiz & Ôn Tập
- [ ] Multi-language support
- [ ] Analytics & Reporting
- [ ] Tích hợp notification (Zalo, Email)
- [ ] A/B testing cho prompt optimization

---

## 9. Metrics Đo Lường Thành Công

| Metric | Mục tiêu | Cách đo |
|---|---|---|
| **Accuracy** | > 95% câu trả lời chính xác | Human review sampling |
| **Hallucination Rate** | < 1% | So sánh output với source |
| **Response Time** | < 3 giây | System monitoring |
| **User Satisfaction** | > 4.5/5 ⭐ | Survey sau mỗi cuộc hội thoại |
| **Escalation Rate** | < 10% | Tỷ lệ chuyển cho người thật |
| **Coverage** | > 90% câu hỏi tự trả lời được | Log analysis |

---

> **Nguyên tắc vàng**: Agent Kute phải luôn trung thực. Nếu không biết → nói không biết. Nếu không chắc → hỏi lại. KHÔNG BAO GIỜ bịa đặt thông tin.
