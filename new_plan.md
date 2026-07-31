```text
                   Discord Channel
                          │
                          ▼
      Lắng nghe tin nhắn mới (Discord Gateway)
                          │
                          ▼
                   Lưu vào Database
                          │
          ┌───────────────┼────────────────┐
          │               │                │
          ▼               ▼                ▼
     Full Text       Metadata         Embedding
                   (channel, author,
                     timestamp)
                                           │
                                           ▼
                                   Vector Database
                                           │
User hỏi                                   │
    │                                      │
    └─────────────────────────────────────► Semantic Search
                                                 │
                                                 ▼
                                         Top 3–5 Messages
                                                 │
                                                 ▼
                                                LLM
                                                 │
                                                 ▼
                                            Câu trả lời
```

Chỉ embedding những tin:
[
dài hơn khoảng 30–50 ký tự,
thuộc các kênh quan trọng (#thông-báo-chính-thức, #quy-định, #faq...),
hoặc có tag như [Thông báo], [Update].
]

những tin rác như hi, hello, ok, thanks sẽ loại bỏ
muốn tìm kiếm thông tin từ kênh khác chính thức, cần gọi /tool_search + nội dung cần search
metadata
{
  "channel": "#thông-báo",
  "author": "Admin",
  "timestamp": "...",
  "message_id": "...",
  "reply_to": "...",
  "edited": false
}