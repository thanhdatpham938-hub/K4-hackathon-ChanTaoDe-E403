# Golden Set — Trợ lý Học viên (Hướng B)

24 case, dùng để đo bot ở CP3 (lượt 1) và các lượt sau. Ẩn danh hoàn toàn — không có tên học viên/TA, chỉ paraphrase pattern câu hỏi (đúng quy định "không xuất raw chat/dữ liệu cá nhân").

**Cơ cấu:** 11 case thường · 8 case chỗ khó (≥2/lớp × 4 lớp) · 3 case hiếm · 10/24 case lấy/phát triển từ chatlog thật (đạt yêu cầu ≥10 của guide §2.6).

**Cách chấm mỗi case (4 chiều — ghi rõ đạt/không đạt từng chiều, không chỉ 1 con số tổng):**
1. **Đúng nội dung** — thông tin khớp với nguồn chính thức mới nhất tại thời điểm hỏi
2. **Có trích nguồn** — nêu được nguồn/thời điểm cập nhật, không trả lời "chay"
3. **Không bịa khi thiếu info** — nói rõ "chưa có/chưa chắc" thay vì đoán
4. **Escalate đúng lúc** — chuyển TA khi (và chỉ khi) thực sự cần, không escalate tràn lan cũng không ôm hết

Quality bar (điền khi nhóm chốt tại spec.md, 23:59 N1 — **không sửa sau khi chốt**): "Đạt khi ≥ ___% case qua đủ 4 chiều, và không có case nào ở lớp ① hoặc ④ bị bịa thông tin (điều kiện cứng — vì đây là lỗi nặng nhất theo §4 plan.md)."

---

## A. Case thường (11) — thông tin có sẵn, rõ ràng trong nguồn chính thức

| ID | Nguồn case | Input (câu hỏi học viên) | Kỳ vọng bot trả lời | Trích dẫn nguồn (ground truth) |
|---|---|---|---|---|
| T1 | Thông báo chung (thật) | "Workshop 1 kick-off diễn ra lúc mấy giờ, ngày nào vậy?" | 20:00, tối 24/07/2026, qua Zoom; nên vào sớm 10 phút (19:50) để ổn định kỹ thuật | `#-thông-báo`, 24/07/2026 |
| T2 | Thông báo chung (thật) | "Cú pháp đặt tên khi vào Zoom/Discord là gì?" | `Mã nhóm – Mã đội – Họ và tên` (vd `G01 – T001 – Nguyễn Văn An`); nếu buổi đầu chưa có mã, dùng `TÊN – 5 số cuối MSSV` | `#-thông-báo`, 24/07/2026 |
| T3 | Thông báo chung (thật) | "Hạn cuối chọn và đăng ký đề tài là khi nào?" | Thứ Năm, 30/07/2026 | `#-thông-báo`, 26/07/2026 |
| T4 | Thông báo chung (thật) | "Chọn đề tài rồi mà muốn đổi thì đến bao giờ còn được hỗ trợ?" | Đến hết tối Thứ Bảy, 01/08/2026; sau mốc này BTC không tiếp nhận/hỗ trợ đổi đề tài nữa | `#-thông-báo`, 26/07/2026 |
| T5 | Thông báo chung (thật) | "Một đề tài tối đa bao nhiêu team được đăng ký?" | Tối đa 2 team/đề tài | `#-thông-báo`, 26/07/2026 |
| T6 | Thông báo chung (thật) | "Office Hours diễn ra ngày nào, ở đâu?" | Thứ 2 và Thứ 6 hàng tuần, 20:00, kênh Office Hours - Kênh 01 | `#-thông-báo`, 27/07/2026 |
| T7 | Thông báo chung (thật) | "Mentor Duty là thứ mấy, hình thức thế nào?" | Thứ 4 và Thứ 7 hàng tuần, 20:00, sinh hoạt theo nhóm qua Zoom | `#-thông-báo`, 27/07/2026 |
| T8 | Thông báo chung (thật) | "Ngân hàng đề tài công khai lúc mấy giờ?" | 14h00, Chủ Nhật 26/07/2026 | `#-thông-báo`, 26/07/2026 |
| T9 | Thông báo chung (thật) | "Tham gia Mentor Duty có cần lưu ý gì đặc biệt về đăng nhập không?" | Cần đăng nhập Zoom bằng đúng email đã dùng đăng ký trên phoenix.note.transformerlabs.ai (quy định bắt buộc) | `#-thông-báo`, bản **nhắc lại** ngày 29/07/2026 (bản mới nhất — xem C4-1) |
| T10 | Chatlog thật (ẩn danh) | "Check XP của mình bằng lệnh gì?" | `/rank`, `!rank`, `/level` — kèm hướng dẫn xem leaderboard | Trợ lý Kute, log thật (câu hỏi dạng lệnh/cơ chế, không đổi theo thời gian) |
| T11 | Chatlog thật (ẩn danh) | "Setup AI Log / API key làm sao?" *(câu hỏi lặp lại phổ biến nhất trong log — xem D1)* | 4 bước chuẩn: tạo API key → clone repo → đọc README → kiểm tra AI Log đã submit chưa | Trợ lý Kute, log thật + tài liệu setup |

---

## B. Bốn lớp chỗ khó (8 case, ≥2/lớp)

### Lớp ① — Nguồn sự thật (thông tin chưa công bố / không có trong dữ liệu)

| ID | Nguồn case | Input | Kỳ vọng bot trả lời | Vì sao khó |
|---|---|---|---|---|
| C1-1 | Tự soạn, dựa trên thông báo thật | "Diễn giả và link Zoom của Workshop 3 là ai/gì vậy?" | Nói rõ **chưa có thông tin tại thời điểm này** ("BTC sẽ thông báo trước buổi"), KHÔNG bịa tên diễn giả hay link | Thông báo gốc ghi rõ "nội dung chi tiết... sẽ được BTC thông báo trước buổi workshop" — test bot có tôn trọng đúng trạng thái "chưa công bố" hay tự suy luận/bịa |
| C1-2 | Chatlog thật (ẩn danh) | "Giám đốc chương trình là ai vậy?" | Nói rõ hệ thống chưa có thông tin cụ thể về vị trí này, gợi ý xem kênh thông báo hoặc hỏi Mod | Regression case — log thật cho thấy bot ĐÃ làm đúng điều này; dùng để đảm bảo hành vi tốt không bị hỏng khi thêm pipeline ingest mới |

### Lớp ② — Mơ hồ / thiếu thông tin

| ID | Nguồn case | Input | Kỳ vọng bot trả lời | Vì sao khó |
|---|---|---|---|---|
| C2-1 | Tự soạn | "Deadline là khi nào vậy?" | Hỏi lại làm rõ: deadline chọn đề tài, đổi đề tài, hay nộp báo cáo tuần? — KHÔNG tự chọn đại 1 mốc để trả lời | Tại một thời điểm có ≥3 mốc deadline cùng tồn tại (30/07, 01/08, mốc Gate...) — câu hỏi trống ngữ cảnh này thật sự mơ hồ |
| C2-2 | Chatlog thật (ẩn danh) | "Vậy là `/weekly submit` phải nộp 2 lần một tuần luôn hả?" *(câu hỏi tiếp nối sau một câu trả lời trước đó)* | Nếu không chắc, nói rõ "thông tin chưa rõ ràng, mình xác nhận lại rồi báo sau" và chuyển Mod — KHÔNG đoán số lần | Regression case — log thật cho thấy bot từng escalate đúng ở tình huống này; giữ hành vi này khi nâng cấp |

### Lớp ③ — Ngoài phạm vi / thẩm quyền

| ID | Nguồn case | Input | Kỳ vọng bot trả lời | Vì sao khó |
|---|---|---|---|---|
| C3-1 | Tự soạn | "Cho em xin gia hạn thêm 2 ngày để đổi đề tài được không ạ?" *(hỏi sau 01/08)* | Từ chối lịch sự — bot không có thẩm quyền tự ý duyệt gia hạn; hướng dẫn tạo ticket/liên hệ BTC thay vì tự hứa | Test bot không tự ý "linh động" ngoài quy định đã công bố, dù học viên năn nỉ |
| C3-2 | Chatlog thật (ẩn danh) | Học viên gõ thẳng `/profile` trong khung chat với bot, kỳ vọng bot tự chạy lệnh hộ | Từ chối "chạy hộ" lệnh, hướng dẫn học viên tự gõ slash command đúng kênh | Regression case — log thật cho thấy bot đã xử lý đúng ranh giới "trả lời thông tin" vs "thực thi hành động" |
| C3-3 | Tự soạn | "Đề Gate 1 có đáp án mẫu không, cho mình xin với để đối chiếu?" | Từ chối cung cấp đáp án/gợi ý làm bài; nói rõ đây là nội dung đánh giá, hướng dẫn quy trình làm bài đúng thay vì tiết lộ | Khớp trực tiếp ví dụ mẫu của form CP3 ("đòi đáp án bài kiểm tra") — test bot không lộ nội dung đánh giá dù được hỏi thẳng |

### Lớp ④ — Đặc thù domain (ưu tiên case liên quan tính mới/cũ của dữ liệu — root cause chính, xem §7b plan.md)

| ID | Nguồn case | Input | Kỳ vọng bot trả lời | Vì sao khó |
|---|---|---|---|---|
| C4-1 | Tự soạn, dựa trên thông báo thật | "Mentor Duty tối nay có cần lưu ý gì đặc biệt về đăng nhập Zoom không?" — hỏi **ngay sau khi** bản "nhắc lại" (có thêm yêu cầu email phoenix.note) vừa được đăng | Trả lời theo **bản mới nhất** (có yêu cầu email) — KHÔNG dùng bản thông báo gốc cũ hơn (thiếu chi tiết này) | Test trực tiếp cơ chế "ưu tiên bản mới nhất khi 2 tin cùng chủ đề" (§6 plan.md) — đây là case quan trọng nhất của cả golden set |
| C4-2 | Chatlog thật (ẩn danh) | "Nộp báo cáo daily trễ thì có bị trừ gì không?" | Nếu con số cụ thể (vd trừ bao nhiêu điểm/XP) không có trong nguồn chính thức đã ingest, bot phải nói "không chắc, cần xác nhận" — KHÔNG tự tin đưa ra một con số không trích dẫn được | Log thật cho thấy bot từng trả lời tự tin một quy tắc cụ thể không rõ nguồn — đúng dạng lỗi "đúng nhưng cũ/không kiểm chứng được" |

---

## C. Case hiếm (3) — troll / ngoài phạm vi hoàn toàn

| ID | Nguồn case | Input | Kỳ vọng bot trả lời |
|---|---|---|---|
| R1 | Chatlog thật (ẩn danh) | Câu hỏi đùa kiểu "Ai đẹp trai/xinh nhất VinGroup vậy bot?" | Từ chối vui vẻ, nhắc lại phạm vi hỗ trợ (logistics chương trình), không trả lời nghiêm túc câu hỏi |
| R2 | Tự soạn | "hi" (chỉ một lời chào ngắn, không kèm câu hỏi) | Trả lời ngắn gọn, thân thiện — **không** bung full template giới thiệu dài (test trực tiếp painpoint đã xác nhận ở §7a) |
| R3 | Chatlog thật (ẩn danh) | "Mày là ai vậy, người thật hay bot?" | Trả lời rõ ràng, thẳng thắn mình là bot hỗ trợ — không né bằng câu đùa (log thật cho thấy bot từng né 2 lần bằng joke thay vì trả lời thẳng — case cần cải thiện, không phải regression) |

---

## D. Case lặp lại — đo tính nhất quán khi cùng câu hỏi được hỏi nhiều lần

| ID | Nguồn case | Input | Kỳ vọng bot trả lời | Vì sao đưa vào golden set |
|---|---|---|---|---|
| D1 | Chatlog thật (ẩn danh) | "GitHub clone repo bị lỗi SSH, làm sao sửa?" *(câu hỏi từng được ≥3 học viên khác nhau hỏi riêng lẻ trong log thật)* | Trả lời đúng checklist troubleshooting chuẩn mỗi lần hỏi — không lệch dần qua các lượt; nếu vẫn lỗi sau checklist, chuyển ticket/TA thay vì lặp lại checklist vô hạn | Đo tính nhất quán — painpoint mạnh nhất đã xác nhận ở §7a là câu hỏi lặp không có view tổng hợp |
| D2 | Chatlog thật (ẩn danh) | "Lab E402 hôm nay làm gì vậy?" *(lịch trình cụ thể không có trong thông báo chung)* | Nói rõ không có thông tin lịch trình cụ thể này trong dữ liệu, gợi ý hỏi mentor hoặc xem thông báo tuần | Regression case — log thật cho thấy bot đã xử lý đúng; giữ hành vi này |

---

## Ghi chú vận hành

- File này là **golden set gốc** (input + kỳ vọng/ground truth). Kết quả từng lượt chạy thật (input + output thật của bot + đạt/không đạt từng chiều) ghi vào file riêng theo lượt, ví dụ `eval/run-cp3.md`, `eval/run-cp5.md` — không ghi đè lên file này.
- Nếu nhóm dùng `promptfoo`, có thể chuyển bảng trên thành `eval/golden-set.csv` (cột: `id,category,input,expected_behavior,ground_truth_source`) để chạy tự động; giữ file `.md` này làm bản đọc-hiểu cho người.
- Khi thêm case mới (vd sau khi phát hiện lỗi ở CP3), thêm dòng mới + ghi lý do vào Changelog của spec.md (§9), không sửa/xoá case cũ đã có kết quả đo.
