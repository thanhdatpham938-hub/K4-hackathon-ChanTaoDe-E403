# 🤖 Chatbot Agent Kute

> Trợ lý AI thông minh trên Discord — trả lời chính xác, không bịa đặt, luôn trích nguồn.

## ⚡ Quick Start

```bash
# 1. Clone & tạo virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate   # Windows

# 2. Cài đặt dependencies
pip install -r requirements.txt

# 3. Cấu hình environment
cp .env.example .env
# Mở .env và điền DISCORD_TOKEN, GEMINI_API_KEY

# 4. (Tuỳ chọn) Thêm tài liệu hướng dẫn vào data/documents/
# Search sẽ đọc trực tiếp lịch sử các kênh Discord bot có quyền xem.

# 5. Chạy bot
python main.py
```

## 📁 Cấu Trúc Thư Mục

```
├── main.py              # Entry point
├── config/              # Cấu hình hệ thống
├── bot/                 # Discord Bot layer
├── agent/               # Agent Controller (bộ não)
├── tools/               # Search & Document tools
├── rag/                 # RAG pipeline (embeddings, vector store)
├── guardrails/          # Bộ lọc an toàn
├── utils/               # Tiện ích (logger, helpers)
├── data/                # Tài liệu & ChromaDB storage
└── tests/               # Unit tests
```

## 🧠 Kiến Trúc

```
Học viên → Discord → Bot Handler → Agent Controller
                                        ├── Guardrails (input filter)
                                        ├── Router (phân loại câu hỏi)
                                        ├── Tools (search / document)
                                        │     ├── Search: lịch sử Discord server
                                        │     └── Document: RAG Pipeline
                                        ├── Guardrails (output filter)
                                        └── Response → Discord → Học viên
```

## 🛡️ Nguyên Tắc An Toàn

- ❌ Không truy xuất thông tin cá nhân
- ❌ Không trả lời ngoài phạm vi khóa học
- ❌ Không bịa đặt thông tin
- ✅ Luôn trích nguồn dẫn chứng
- ✅ Chuyển cho người thật khi không chắc chắn

## Tìm kiếm Discord

Khi được mention trong một server, bot tìm các tin nhắn liên quan trong các
text channel mà bot có quyền **View Channel** và **Read Message History**. Bot
không ghi tin nhắn vào database. Có thể giới hạn phạm vi mỗi lần tìm bằng:

```env
DISCORD_SEARCH_MAX_CHANNELS=30
DISCORD_SEARCH_MESSAGES_PER_CHANNEL=100
```
