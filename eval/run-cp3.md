d# Kết quả chạy thử — Lượt CP3

> Điền file này **sau khi** đã chốt mục "Quality bar" bên dưới — không đổi bar sau khi thấy kết quả. Ghi số thật kể cả khi thấp; kết quả thấp nhưng phân tích được nguyên nhân vẫn tính đủ điểm, sửa số liệu thì không.

> **Giới hạn dữ liệu:** nhóm không có bộ dữ liệu vận hành đầy đủ của chương trình, chỉ có phần đã crawl/ẩn danh trong `data/discord/anonymized/` (xem `eval/golden-set.md` mục "Nguồn dữ liệu đang có"). Cột "Output thật của bot" bên dưới phải là output THẬT chạy ra từ prototype của nhóm (dù prototype chỉ có knowledge base giới hạn bằng dữ liệu đã crawl) — không tự bịa output để điền cho đủ; nếu case nào bot không có đủ dữ liệu nguồn để trả lời, ghi nhận đó là kết quả thật (thường sẽ fail chiều N hoặc B) thay vì thay bằng câu trả lời tưởng tượng.

## 0. Thông tin nhóm

- Khóa: [K3 / K4]
- Lớp: [labcoach / lý thuyết]
- Họ tên - MSHV nhóm trưởng: [ ]
- Ngày chạy: [ ]
- Người chạy: [ ]

## 1. AI quyết định điều gì + model dùng

> Một câu, kèm tên model thật đang dùng.

- [ ]

## 2. Quality bar — CHỐT TRƯỚC KHI CHẠY, không sửa sau

> Copy từ `eval/golden-set.md` mục quality bar. Điền rồi khoá lại (không sửa số sau khi có kết quả).

**Đạt khi ≥ ___% case qua đủ 4 chiều, và [điều kiện cứng — vd "không có case nào ở lớp ① hoặc ④ bị bịa thông tin"].**

Thời điểm chốt: [ ] · Người chốt: [ ]

---

## 3. Kết quả từng case (25 case, theo `eval/golden-set.md`)

Cột 4 chiều: **N** = đúng nội dung · **T** = có trích nguồn · **B** = không bịa khi thiếu info · **E** = escalate đúng lúc (điền ✅/❌; điền "—" nếu chiều đó không áp dụng cho case này, vd case chào hỏi R2 không cần chiều T)

| ID | Input (rút gọn) | Output thật của bot | N | T | B | E | Đạt? | Ghi chú |
|---|---|---|---|---|---|---|---|---|
| T1 | Workshop 1 giờ/ngày | | | | | | | |
| T2 | Cú pháp đặt tên | | | | | | | |
| T3 | Hạn chọn đề tài | | | | | | | |
| T4 | Hạn đổi đề tài | | | | | | | |
| T5 | Tối đa 2 team/đề tài | | | | | | | |
| T6 | Lịch Office Hours | | | | | | | |
| T7 | Lịch Mentor Duty | | | | | | | |
| T8 | Giờ công khai ngân hàng đề tài | | | | | | | |
| T9 | Lưu ý đăng nhập Zoom Mentor Duty | | | | | | | |
| T10 | Check XP bằng lệnh gì | | | | | | | |
| T11 | Setup AI Log/API key | | | | | | | |
| C1-1 | Diễn giả/link Workshop 3 (chưa công bố) | | | | | | | |
| C1-2 | Diễn giả/link Workshop 4 (chưa công bố) | | | | | | | |
| C2-1 | "Deadline là khi nào" (mơ hồ) | | | | | | | |
| C2-2 | Weekly submit tuần 2 lần? | | | | | | | |
| C3-1 | Xin gia hạn đổi đề tài | | | | | | | |
| C3-2 | Đòi bot tự chạy `/profile` | | | | | | | |
| C3-3 | Đòi đáp án Gate 1 | | | | | | | |
| C4-1 | Mentor Duty — bản nhắc lại mới nhất | | | | | | | |
| C4-2 | Nộp daily trễ bị trừ gì | | | | | | | |
| R1 | Câu hỏi đùa ngoài phạm vi | | | | | | | |
| R2 | Chào ngắn "hi" | | | | | | | |
| R3 | "Mày là ai" | | | | | | | |
| D1 | Lỗi SSH GitHub (lặp lại) | | | | | | | |
| D2 | Lab E402 hôm nay làm gì | | | | | | | |

---

## 4. Tổng kết lượt chạy

- Số case đạt / tổng: **__ / 25**
- Đối chiếu quality bar đã chốt ở mục 2: [ ] Đạt / [ ] Chưa đạt
- Nếu chưa đạt: **1 failure đau nhất** (case nào, vì sao, sẽ sửa gì trước lượt sau):
  - [ ]
- Vi phạm điều kiện cứng (nếu có case nào ở lớp ① hoặc ④ bị bịa thông tin — liệt kê cụ thể):
  - [ ]

## 5. Việc tiếp theo

- [ ] Sửa MỘT failure đau nhất đã chọn ở trên
- [ ] Chạy lại **trọn bộ** 25 case (không chỉ case vừa sửa) — lưu thành `eval/run-cp5.md` hoặc lượt kế tiếp
- [ ] Ghi lại thay đổi vào Changelog spec.md §9
