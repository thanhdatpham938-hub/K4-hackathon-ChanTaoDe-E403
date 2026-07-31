# Workflow — Discord Mockup Studio (Team Alpha)

Tài liệu mô tả luồng sử dụng (user flow) của UI Discord giả lập trong `discord-buddy-ui`, dựa trên các route và component hiện có trong `src/routes/` và `src/components/discord/`.

## 1. Tổng quan sản phẩm

Mô phỏng một Discord server "Team Alpha" gồm 3 màn hình chính, xoay quanh một nhân vật AI Agent đóng vai trò trợ lý của team: tổng hợp hoạt động, trả lời nhanh, nhắc lịch.

| Route | Màn hình | Vai trò |
|---|---|---|
| `/` | `#general` | Chat chung của team, có bản tin tổng hợp hằng ngày do AI Agent đăng |
| `/thong-bao-chung` | `#thông-báo-chung` | Kênh thông báo một chiều từ quản trị/thành viên tới `@everyone` |
| `/ai-agent` | `#ai-agent` (khoá riêng) | Kênh 1-1 giữa user (`DatPham`) và AI Agent, dùng lệnh nhanh |

Layout dùng chung (`DiscordShell`): rail server ở ngoài cùng → sidebar danh sách kênh (nhóm theo `channelGroups`) → khung nội dung kênh → (tuỳ màn) danh sách thành viên (`MemberList`, nhóm theo vai trò: Quản trị / Lead / Thành viên / AI Bot / Offline).

## 2. Sơ đồ điều hướng

```mermaid
flowchart LR
    Sidebar["Sidebar kênh\n(luôn hiển thị)"]
    General["#general\nChat + AI daily summary"]
    Announce["#thông-báo-chung\nĐăng & xem thông báo"]
    Agent["#ai-agent\nChat riêng với AI"]
    Other["Các kênh khác\n(chưa có route,\nchỉ là placeholder)"]

    Sidebar -->|click kênh| General
    Sidebar -->|click kênh| Announce
    Sidebar -->|click kênh| Agent
    Sidebar -.->|chưa nối route| Other
```

Chuyển kênh = client-side navigation (`@tanstack/react-router` `<Link>`), không reload trang; trạng thái chat của từng kênh là state cục bộ trong component nên **không lưu lại** khi rời trang.

## 3. Luồng #general — chat chính của team

```mermaid
flowchart TD
    A[Vào #general] --> B[Đọc lịch sử tin nhắn]
    B --> C{Có bản tin AI\n'TỔNG HỢP HÀNG NGÀY'?}
    C -->|Có| D[Xem lịch họp / file mới / tiến độ dự án]
    C -->|Không cần| E[Gõ tin nhắn mới]
    B --> F[Bấm reaction có sẵn 👍/✅/🎉]
    E --> G{Gõ '@'?}
    G -->|Có| H[Popup gợi ý thành viên\n↑↓ chọn, Enter/Tab để chèn]
    H --> I[Chèn @tên vào ô soạn]
    G -->|Không| J[Enter để gửi]
    I --> J
    J --> K[Tin nhắn mới nối vào cuối,\nauto-scroll xuống]
```

Chi tiết đáng chú ý:
- **Bản tin AI (`BotSummary`)**: tin nhắn thứ 4 trong seed data, đóng vai trò minh hoạ giá trị cốt lõi của AI Agent — tự tổng hợp lịch họp, file mới, tiến độ dự án — và gợi ý gõ lệnh `/summary` để xem chi tiết (dẫn người dùng sang kênh `#ai-agent`).
- **Mention autocomplete**: gõ `@` + ký tự → lọc trong toàn bộ `memberGroups`, hỗ trợ điều hướng bàn phím đầy đủ (↑/↓/Enter/Tab/Esc).
- **Gửi tin nhắn**: chỉ append vào state cục bộ (`useState`), không có backend — refresh trang sẽ mất tin nhắn vừa gửi.
- Vạch đỏ "MỚI" cố định ở cuối danh sách seed, mô phỏng ranh giới tin chưa đọc.

## 4. Luồng #thông-báo-chung — đăng thông báo

```mermaid
flowchart TD
    A[Vào #thông-báo-chung] --> B[Xem danh sách thông báo\n đã ghim/chưa ghim]
    B --> C[Nhập tiêu đề tuỳ chọn]
    C --> D[Nhập nội dung]
    D --> E{Bật tuỳ chọn?}
    E -->|@everyone| F[Toggle bật/tắt]
    E -->|Ghim| G[Toggle bật/tắt]
    F --> H[Bấm 'Đăng thông báo'\nhoặc Ctrl/⌘+Enter]
    G --> H
    D --> H
    H --> I[Thông báo mới xuất hiện cuối danh sách,\nauto-scroll xuống]
```

Nút "Đăng thông báo" bị disable khi nội dung rỗng. Thông báo mới luôn gắn tác giả `DatPham` (user hiện tại được hard-code trong UI).

## 5. Luồng #ai-agent — trợ lý AI riêng tư

```mermaid
flowchart TD
    A[Vào #ai-agent] --> B[Xem lời chào mở đầu của AI]
    B --> C{Chọn cách tương tác}
    C -->|Bấm quick command| D["/summary · /tasks · /standup · /remind"]
    C -->|Gõ tự do + Enter| E[Nhập câu hỏi bất kỳ]
    D --> F[Hiện 'AI Agent đang soạn tin…' ~700ms]
    E --> F
    F --> G{Input khớp lệnh nào?}
    G -->|/summary| H[Trả lời: tổng hợp hoạt động hôm nay]
    G -->|/tasks| I[Trả lời: danh sách task đang mở]
    G -->|/standup| J[Trả lời: bản nháp báo cáo standup]
    G -->|/remind| K[Trả lời: xác nhận đã đặt nhắc lịch]
    G -->|Không khớp lệnh nào| L[Trả lời mặc định:\nghi nhận câu hỏi + gợi ý thử lệnh có sẵn]
    H & I & J & K & L --> M[Tin trả lời nối vào cuối hội thoại,\nauto-scroll xuống]
```

Đây là màn hình thể hiện rõ nhất **giá trị AI** của sản phẩm:
- 4 lệnh nhanh (`quickCommands`) hiển thị sẵn dưới dạng chip bấm được, không cần nhớ cú pháp.
- Phản hồi hiện tại là **rule-based giả lập** (hàm `reply()` so khớp tiền tố chuỗi), chưa gọi LLM/API thật — đây là chỗ cần thay bằng AI backend thật khi chuyển từ mockup sang sản phẩm.
- Có độ trễ giả lập (`setTimeout` 700ms) + trạng thái "đang soạn tin" để mô phỏng cảm giác bot đang xử lý.

## 6. Giới hạn hiện tại của mockup (cần lưu ý khi phát triển tiếp)

- **Không có state toàn cục / backend**: mỗi kênh giữ state riêng bằng `useState`; chuyển kênh hoặc reload sẽ mất toàn bộ tin nhắn vừa nhập.
- **User hiện tại bị hard-code** là `DatPham` trong mọi kênh — chưa có cơ chế đăng nhập/đổi user.
- **AI Agent trả lời theo rule cố định**, chưa nối với model thật — là điểm nối tiếp theo nếu muốn biến mockup thành sản phẩm dùng được.
- Nhiều kênh trong sidebar (`thảo-luận-chung`, `dự-án-alpha`, các voice channel...) **chưa có route thật**, chỉ là `<button>` tĩnh — bấm vào không chuyển màn hình.
