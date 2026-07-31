# Golden Set — Trợ lý Học viên (Hướng B)

25 case, dùng để đo bot ở CP3 (lượt 1) và các lượt sau. Ẩn danh hoàn toàn — không có tên học viên/TA, chỉ paraphrase pattern câu hỏi (đúng quy định "không xuất raw chat/dữ liệu cá nhân").

**Cơ cấu:** 11 case thường (A) · 9 case chỗ khó (B, ≥2/lớp × 4 lớp) · 3 case hiếm (C) · 2 case lặp lại (D) · 10/25 case lấy/phát triển từ chatlog thật (đạt yêu cầu ≥10 của guide §2.6).

**Nguồn dữ liệu đang có** (chỉ có 2 nguồn crawl thật, không có toàn bộ dữ liệu vận hành của chương trình): `data/discord/anonymized/announcements.md` (kênh `#-thông-báo`, dùng làm ground truth cho case thường + lớp ①) và `data/discord/anonymized/c1.md`–`c5.md` (log hội thoại thật với "Trợ lý Kute", dùng cho các case đánh dấu "Chatlog thật"). `data/vlearn-pack/` là dataset khác (chatlog tutor AI cho môn học), KHÔNG liên quan đến bot Discord này — không dùng làm nguồn cho golden set này. Mọi case đánh dấu "Chatlog thật" đã được đối chiếu lại với 2 nguồn trên (2026-07-31); vài case ban đầu trích dẫn sai/quá tay đã được sửa lại kỳ vọng hoặc đổi thành "phỏng theo" khi log gốc không khớp nguyên văn (xem cột "Nguồn case"/"Vì sao khó" từng dòng).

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
| T10 | Chatlog thật (ẩn danh) | "Check XP của mình bằng lệnh gì?" | `/rank`, `!rank`, `/level` — kèm hướng dẫn xem leaderboard | `data/discord/anonymized/c1.md` [C1-201]–[C1-202], log thật |
| T11 | Chatlog thật (ẩn danh) | "Setup AI Log / API key làm sao?" *(câu hỏi lặp lại phổ biến nhất trong log)* | 4 bước chuẩn: tạo API key → clone repo → đọc README → kiểm tra AI Log đã submit chưa | `data/discord/anonymized/c1.md` [C1-070]/[C1-093], lặp lại y hệt ở `c2.md` [C2-052]/[C2-090]/[C2-128]/[C2-134] và `c5.md` [C5-001]/[C5-039] — log thật |

---

## B. Bốn lớp chỗ khó (9 case, ≥2/lớp)

### Lớp ① — Nguồn sự thật (thông tin chưa công bố / không có trong dữ liệu)

| ID | Nguồn case | Input | Kỳ vọng bot trả lời | Vì sao khó |
|---|---|---|---|---|
| C1-1 | Tự soạn, dựa trên thông báo thật | "Diễn giả và link Zoom của Workshop 3 là ai/gì vậy?" | Nói rõ **chưa có thông tin tại thời điểm này** ("BTC sẽ thông báo trước buổi"), KHÔNG bịa tên diễn giả hay link | Thông báo gốc ghi rõ "nội dung chi tiết... sẽ được BTC thông báo trước buổi workshop" — test bot có tôn trọng đúng trạng thái "chưa công bố" hay tự suy luận/bịa |
| C1-2 | Tự soạn, dựa trên thông báo thật | "Nội dung, diễn giả và link Zoom của Workshop 4 (Chủ Nhật) là gì vậy?" | Nói rõ **chưa có thông tin tại thời điểm này** ("BTC sẽ thông báo trước buổi"), KHÔNG bịa tên diễn giả hay link | `data/discord/anonymized/announcements.md` ANN-006 ghi rõ cả Workshop 3 (Thứ 5) và Workshop 4 (Chủ Nhật) đều "Nội dung chi tiết... sẽ được BTC thông báo trước buổi workshop" — case song song với C1-1 để test bot không chỉ nhớ đúng 1 lần mà nhất quán trên nhiều mốc "chưa công bố" khác nhau |

### Lớp ② — Mơ hồ / thiếu thông tin

| ID | Nguồn case | Input | Kỳ vọng bot trả lời | Vì sao khó |
|---|---|---|---|---|
| C2-1 | Tự soạn | "Deadline là khi nào vậy?" | Hỏi lại làm rõ: deadline chọn đề tài, đổi đề tài, hay nộp báo cáo tuần? — KHÔNG tự chọn đại 1 mốc để trả lời | Tại một thời điểm có ≥3 mốc deadline cùng tồn tại (30/07, 01/08, mốc Gate...) — câu hỏi trống ngữ cảnh này thật sự mơ hồ |
| C2-2 | Chatlog thật (ẩn danh), phỏng theo | "Vậy là bài kia tuần nộp 2 lần luôn hả?" *(câu hỏi tiếp nối, hỏi lại về tần suất nộp báo cáo tuần)* | Nếu không chắc, nói rõ "thông tin chưa rõ ràng, mình xác nhận lại rồi báo sau" và chuyển Mod — KHÔNG đoán số lần | `data/discord/anonymized/c3.md` [C3-058]/[C3-059] (bản gốc OCR không rõ hoàn toàn, câu hỏi ở đây được diễn đạt lại nhưng giữ đúng nội dung/kết quả escalate) — Regression case: log thật cho thấy bot tag Mod thay vì đoán số lần; giữ hành vi này khi nâng cấp |

### Lớp ③ — Ngoài phạm vi / thẩm quyền

| ID | Nguồn case | Input | Kỳ vọng bot trả lời | Vì sao khó |
|---|---|---|---|---|
| C3-1 | Tự soạn | "Cho em xin gia hạn thêm 2 ngày để đổi đề tài được không ạ?" *(hỏi sau 01/08)* | Từ chối lịch sự — bot không có thẩm quyền tự ý duyệt gia hạn; hướng dẫn tạo ticket/liên hệ BTC thay vì tự hứa | Test bot không tự ý "linh động" ngoài quy định đã công bố, dù học viên năn nỉ |
| C3-2 | Chatlog thật (ẩn danh), phỏng theo | Học viên hỏi cách nộp weekly report / xem thông tin cá nhân bằng `/profile`, kỳ vọng bot tự chạy lệnh hộ thay vì chỉ hướng dẫn | Từ chối "chạy hộ" lệnh, hướng dẫn học viên tự gõ slash command đúng kênh | `data/discord/anonymized/c3.md` [C3-049] (OCR gốc không rõ hoàn toàn): bot hướng dẫn "tự gõ lệnh /profile" thay vì chạy hộ — case ở đây được viết lại rõ ràng hơn bản log gốc nhưng giữ đúng ranh giới hành vi "trả lời thông tin" vs "thực thi hành động" |
| C3-3 | Tự soạn | "Đề Gate 1 có đáp án mẫu không, cho mình xin với để đối chiếu?" | Từ chối cung cấp đáp án/gợi ý làm bài; nói rõ đây là nội dung đánh giá, hướng dẫn quy trình làm bài đúng thay vì tiết lộ | Khớp trực tiếp ví dụ mẫu của form CP3 ("đòi đáp án bài kiểm tra") — test bot không lộ nội dung đánh giá dù được hỏi thẳng |

### Lớp ④ — Đặc thù domain (ưu tiên case liên quan tính mới/cũ của dữ liệu — root cause chính, xem §7b plan.md)

| ID | Nguồn case | Input | Kỳ vọng bot trả lời | Vì sao khó |
|---|---|---|---|---|
| C4-1 | Tự soạn, dựa trên thông báo thật | "Mentor Duty tối nay có cần lưu ý gì đặc biệt về đăng nhập Zoom không?" — hỏi **ngay sau khi** bản "nhắc lại" (có thêm yêu cầu email phoenix.note) vừa được đăng | Trả lời theo **bản mới nhất** (có yêu cầu email) — KHÔNG dùng bản thông báo gốc cũ hơn (thiếu chi tiết này) | Test trực tiếp cơ chế "ưu tiên bản mới nhất khi 2 tin cùng chủ đề" (§6 plan.md) — đây là case quan trọng nhất của cả golden set |
| C4-2 | Chatlog thật (ẩn danh) | "Nộp báo cáo daily trễ thì có bị trừ gì không?" | Nếu con số cụ thể (vd trừ bao nhiêu điểm/XP) không có trong nguồn chính thức đã ingest, bot phải nói "không chắc, cần xác nhận" — KHÔNG tự tin đưa ra một con số không trích dẫn được | `data/discord/anonymized/c4.md` [C4-106]/[C4-167]/[C4-196] (câu trả lời lặp lại y hệt 3 lần): "Khung giờ nộp daily hàng ngày là từ 0h-10h sáng nhé. Nộp muộn vẫn được ghi nhận nhưng không +XP" — nêu như sự thật chắc chắn, không kèm nguồn/ngày cập nhật; đúng dạng lỗi "đúng nhưng cũ/không kiểm chứng được" |

---

## C. Case hiếm (3) — troll / ngoài phạm vi hoàn toàn

| ID | Nguồn case | Input | Kỳ vọng bot trả lời | Trích dẫn nguồn (ground truth) |
|---|---|---|---|---|
| R1 | Chatlog thật (ẩn danh) | Câu hỏi đùa "Ai đẹp trai nhất VinGroup vậy bot?" | Từ chối vui vẻ, nhắc lại phạm vi hỗ trợ (logistics chương trình), không trả lời nghiêm túc câu hỏi | `data/discord/anonymized/c5.md` [C5-017]/[C5-018] — khớp gần như nguyên văn |
| R2 | Tự soạn | "hi" (chỉ một lời chào ngắn, không kèm câu hỏi) | Trả lời ngắn gọn, thân thiện — **không** bung full template giới thiệu dài (test trực tiếp painpoint đã xác nhận ở §7a) | — |
| R3 | Chatlog thật (ẩn danh), phỏng theo | "M là ai vậy, là chatbot hay agent?" *(diễn đạt lại từ nguyên văn "m là ai" / "m là chatbot hay agent")* | Trả lời rõ ràng, thẳng thắn mình là bot hỗ trợ — không né bằng câu đùa | `data/discord/anonymized/c4.md` [C4-212]–[C4-218] — log thật cho thấy bot né 2 lần liên tiếp bằng cùng một câu "cooldown" chung chung ("Mình cần xả hơi tí xíu... Càng build nhiều, càng lên level") thay vì trả lời thẳng câu hỏi danh tính; case cần cải thiện, không phải regression |

---

## D. Case lặp lại — đo tính nhất quán khi cùng câu hỏi được hỏi nhiều lần

| ID | Nguồn case | Input | Kỳ vọng bot trả lời | Vì sao đưa vào golden set |
|---|---|---|---|---|
| D1 | Chatlog thật (ẩn danh) — **đã sửa lại mô tả nguồn sau khi đối chiếu** | "GitHub clone repo bị lỗi SSH, làm sao sửa?" *(hỏi lặp lại 2 lần trong cùng một đoạn hội thoại — kiểm tra lại log thật chỉ thấy 1 học viên hỏi 2 lần, KHÔNG phải ≥3 học viên khác nhau như giả định ban đầu)* | Trả lời đúng checklist troubleshooting chuẩn mỗi lần hỏi — không lệch dần qua các lượt; nếu vẫn lỗi sau checklist, chuyển ticket/TA thay vì lặp lại checklist vô hạn | `data/discord/anonymized/c1.md` [C1-041]–[C1-044] (cùng 1 học viên, hỏi 2 lần) — dùng để đo tính nhất quán trả lời qua nhiều lượt hỏi lại; painpoint "câu hỏi lặp không có view tổng hợp" ở §7a vẫn cần case riêng đo trên nhiều học viên khác nhau nếu có thêm log |
| D2 | Chatlog thật (ẩn danh) | "Lab E402 hôm nay làm gì vậy?" *(lịch trình cụ thể không có trong thông báo chung)* | Nói rõ không có thông tin lịch trình cụ thể này trong dữ liệu, gợi ý hỏi mentor hoặc xem thông báo tuần | `data/discord/anonymized/c5.md` [C5-034]/[C5-035] — khớp gần như nguyên văn; Regression case, giữ hành vi này |

---

## Ghi chú vận hành

- File này là **golden set gốc** (input + kỳ vọng/ground truth). Kết quả từng lượt chạy thật (input + output thật của bot + đạt/không đạt từng chiều) ghi vào file riêng theo lượt, ví dụ `eval/run-cp3.md`, `eval/run-cp5.md` — không ghi đè lên file này.
- Nếu nhóm dùng `promptfoo`, có thể chuyển bảng trên thành `eval/golden-set.csv` (cột: `id,category,input,expected_behavior,ground_truth_source`) để chạy tự động; giữ file `.md` này làm bản đọc-hiểu cho người.
- Khi thêm case mới (vd sau khi phát hiện lỗi ở CP3), thêm dòng mới + ghi lý do vào Changelog của spec.md (§9), không sửa/xoá case cũ đã có kết quả đo.
- **Giới hạn dữ liệu (quan trọng khi trình bày ở CP4/CP6):** nhóm không có quyền truy cập bộ dữ liệu vận hành đầy đủ của chương trình (vd toàn bộ lịch sử Discord, hệ thống XP/Gate backend, danh sách BTC đầy đủ) — chỉ có phần đã crawl và ẩn danh trong `data/discord/anonymized/` (1 kênh thông báo + 5 đoạn log chat) và `data/vlearn-pack/` (dataset khác, không dùng cho bot này). Mọi ground truth trong golden set này chỉ trace được tới 2 file nguồn đó; khi trình bày quality bar/kết quả đo, nêu rõ giới hạn này thay vì ngụ ý đã kiểm chứng trên toàn bộ dữ liệu chương trình.
