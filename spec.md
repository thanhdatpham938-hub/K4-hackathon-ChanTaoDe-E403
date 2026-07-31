# AI SPEC — Trợ lý Học viên: Đồng bộ nguồn chính thức + ưu tiên bản mới nhất · Nhóm [XX] · Zone [X]
Hướng: [x] B — Trợ lý Học viên  [ ] A — VLearn  [ ] C — Làn mở
Loại: [x] Tối ưu tính năng có sẵn (Trợ lý Kute) &nbsp;&nbsp;[ ] Tính năng mới

> Kế thừa nền kiến thức + hành vi đã có của **Trợ lý Kute** (bot Discord đang chạy thật trong server AI20K Build Phase). Không dựng bot từ đầu — bổ sung một pipeline ingest kênh `#-thông-báo` làm nguồn cập nhật tự động, và siết lại quyết định AI trung tâm để bot phân biệt "đã đồng bộ, có nguồn mới" vs "chưa có / có thể đã cũ".

---

## §1. User & Job

- **Job executor:** học viên khoá A20K Build Phase, đang gõ câu hỏi logistics cụ thể (deadline / link / quy định) trong Discord **ngay trước lúc cần hành động** theo thông tin đó — nộp bài, vào Zoom đúng giờ, đăng ký/đổi đề tài đúng hạn.
- **Core JTBD** (không tên sản phẩm/AI): *Khi có nhiều thông báo cùng chủ đề xuất hiện gần nhau (thông báo gốc + bản nhắc lại/đính chính), xác nhận được phiên bản mới nhất trước khi hành động, để không lỡ deadline hoặc thiếu bước bắt buộc.*
- **Problem statement** (KHÔNG chữ AI): Khi BTC đăng lại/nhắc lại một thông báo cùng chủ đề (vd. lịch Mentor Duty được nhắc lại kèm yêu cầu mới "đăng nhập Zoom bằng email đã đăng ký trên phoenix.note"), người trả lời câu hỏi lặp lại vẫn dựa trên bản đầu vì kiến thức nền được **nhập liệu thủ công**, không có version/timestamp đi kèm — học viên nhận câu trả lời "đúng nhưng cũ", tự tin hành động sai và không nghi ngờ gì.
- **Đang giải quyết bằng gì hôm nay, fail ở đâu:** học viên hỏi lại Trợ lý Kute hoặc dò ngược trong lịch sử kênh `#-thông-báo`; bot trả lời real-time nhưng kiến thức nền do người nhập thủ công nên không có tín hiệu "đang cũ" — thất bại chính không phải bịa thông tin mà là **trả lời tự tin theo dữ liệu đã lỗi thời**.

### Evidence (chuẩn B — mining trên log thật `data/discord/anonymized/c1.md`–`c5.md`, tổng **467 lượt hỏi của học viên / 356 lượt trả lời của bot**)

- **Phương pháp đếm:** đọc toàn bộ 5 đoạn log (30/07, server AI20K Build Phase), phân loại từng lượt hỏi của học viên theo chủ đề lặp lại bằng khớp cụm từ khoá (`grep -i` trên bản gốc, kiểm lại bằng đọc tay), đếm số lần xuất hiện của khối trả lời giống hệt nhau.
  - Câu hỏi "setup AI Log / API key" (cùng một khối trả lời 4-5 bước lặp lại y hệt): **10/467 lượt (~2,1%)**, trải đều trên 4/5 đoạn log (`c1.md` [C1-070], `c2.md` [C2-052]/[C2-090]/[C2-128]/[C2-134], `c3.md` [C3-...]×2, `c4.md`×1, `c5.md` [C5-001]/[C5-039]).
  - Câu hỏi liên quan XP/rank/leaderboard: **34/467 lượt (~7,3%)** (đếm bằng khớp `/rank|check XP|kiểm tra XP|xem XP|thứ hạng`).
  - Bot dùng cơ chế "tag Mod vì chưa chắc": xuất hiện **72 lần** trong 356 lượt bot trả lời (đếm bằng khớp `tag Mod|@Mod|chưa chắc|chưa có đủ thông tin`) — cho thấy cơ chế escalate đã tồn tại nhưng áp dụng không nhất quán (cùng dạng câu hỏi, lúc escalate đúng — vd `c3.md` [C3-058]/[C3-059] — lúc trả lời tự tin một con số không có nguồn — vd `c4.md` [C4-106]/[C4-167]/[C4-196]).
  - **Case trọng tâm minh chứng root cause "đúng nhưng cũ":** kênh `#-thông-báo` có 2 tin cùng chủ đề Mentor Duty cách nhau vài ngày — `announcements.md` ANN-006 (26/07) không có yêu cầu đăng nhập email phoenix.note, ANN-008 "THÔNG BÁO NHẮC LẠI" (29/07) bổ sung yêu cầu bắt buộc này. Không có version/timestamp gắn vào dữ liệu nguồn của bot hiện tại → không có cơ chế nào đảm bảo bot ưu tiên ANN-008 khi được hỏi sau thời điểm đó.

- **≥5 quote/ví dụ nguyên văn:**
  1. `c4.md` [C4-106]/[C4-167]/[C4-196] (bot lặp lại y hệt 3 lần, không trích nguồn): *"Khung giờ nộp daily hàng ngày là từ 0h-10h sáng nhé. Nộp muộn vẫn được ghi nhận nhưng không +XP"* — nêu như sự thật chắc chắn, không có ngày cập nhật.
  2. `c5.md` [C5-019]/[C5-021]: *"Hiện tại dữ liệu FAQ của mình không có thông tin cụ thể về Giám đốc chương trình... Check lại bài đăng trong kênh #announcements... hỏi trực tiếp các anh chị Mod."* — trong khi `announcements.md` ANN-002 (25/07) đã nêu rõ vị trí này — minh chứng trực tiếp cho việc dữ liệu nguồn của bot không đồng bộ với kênh thông báo thật.
  3. `c1.md` [C1-060] (trả lời cho lời chào ngắn "Hello"): bot trả về nguyên đoạn giới thiệu dài đầy đủ — không phân biệt độ dài input.
  4. `c4.md` [C4-212]–[C4-218]: hỏi 2 lần liên tiếp "m là ai" / "m là chatbot hay agent", bot né cả 2 lần bằng cùng một câu cooldown chung chung thay vì trả lời thẳng.
  5. `c3.md` [C3-058]/[C3-059]: học viên hỏi lại về tần suất nộp `/weekly submit`, bot tag Mod thay vì đoán số lần — ví dụ escalate đúng, cần giữ khi nâng cấp.

- **Khảo sát (chuẩn A) — ⚠️ CHƯA THỰC HIỆN, cần hoàn tất trước 23:59 N1:**
  - [ ] n = ___ người ngoài nhóm (mục tiêu ≥20) · % xác nhận pain "từng nhận câu trả lời logistics đúng-nhưng-cũ từ Trợ lý Kute": ___%
  - [ ] Log câu hỏi khảo sát + từng câu trả lời nguyên văn: lưu tại `validation/khao-sat-cp1.md` (tạo file khi khảo sát xong)

---

## §2. Impact & quyết định chọn

### Bảng impact ≥3 ứng viên

| Ứng viên | Bao nhiêu người gặp | Tần suất | Tốn gì mỗi lần | Build nổi trong sự kiện? | Chọn? |
|---|---|---|---|---|---|
| **(1) Nhận diện intent (chào hỏi/hỏi bài/hỏi logistics) để trả lời đúng cỡ** | Ít nhất 2 lượt chào ngắn nhận full template thấy trong log (`c1.md` [C1-060]/[C1-080]); khả năng lặp cao hơn nếu đếm hết log dài hơn | Mỗi lần có học viên mới gõ lời chào/tin cụt | Vài giây đọc thừa cho học viên — khó chịu nhẹ, không có hậu quả hành động sai | Có — dễ build (rule/intent classifier ngắn) | Loại |
| **(2) Bản tin cuối ngày cho TA (câu hỏi tồn, chủ đề hỏi nhiều nhất)** | Toàn bộ TA/Mod trực (không đếm được số TA cụ thể từ log học viên) | 1 lần/ngày | Thời gian TA tự tổng hợp thủ công — tiết kiệm được nhưng không chặn hậu quả trực tiếp cho học viên | Có, nhưng giá trị đo lường khó (không có user học viên trực tiếp thử) | Loại |
| **(3) Pipeline đồng bộ `#-thông-báo` + ưu tiên bản mới nhất khi trả lời logistics** *(chọn)* | Toàn bộ ~1.000 học viên khoá, trực tiếp nhất là học viên hỏi lại các mốc deadline/lịch cố định (Office Hours, Mentor Duty, hạn chọn/đổi đề tài) — case Mentor Duty đã có bằng chứng thật về khoảng hở dữ liệu (ANN-006 → ANN-008) | Mỗi lần BTC đăng thông báo mới/nhắc lại (đã thấy ≥8 thông báo trong 6 ngày đầu chương trình) và mỗi lượt học viên hỏi lại chủ đề đó | Nộp trễ / lỡ Zoom / lỡ hạn đổi đề tài — **hậu quả hành động trực tiếp, đắt nhất trong 3 ứng viên** | Có — nguồn ground truth thật đã có sẵn (`announcements.md`), không cần tự dựng "nguồn chính thức mini" | **Chọn** |

### Ứng viên đã loại + vì sao
- **(1) Intent-sizing:** pain có thật (xem quote #3 ở §1) nhưng cost-of-error thấp — chỉ gây khó chịu, không gây hành động sai. Root cause quan trọng hơn (dữ liệu cũ) không được giải quyết nếu chỉ làm mục này.
- **(2) Bản tin cuối ngày TA:** giải quyết đúng painpoint "câu hỏi lặp không có view tổng hợp" (xác nhận mạnh nhất ở §7a plan.md — cơ chế XP/AI-log setup lặp ≥10 lần) nhưng đối tượng hưởng lợi trực tiếp là TA, không phải học viên — khó demo "1 user · 1 việc · 1 kết quả" đúng lát cắt, và khó validate với ≥3 willing user học viên theo tiêu chí nghiệm thu 5.

### Ứng viên chọn + vì sao (bằng số)
Chọn **(3)** vì: (a) cost-of-error rõ nhất — sai/cũ deadline có hậu quả hành động trực tiếp (nộp trễ, lỡ Zoom, lỡ mốc đổi đề tài 01/08), trong khi (1) và (2) chỉ gây bất tiện; (b) đã có bằng chứng thật, cụ thể, đo lại được (case ANN-006 → ANN-008, không phải giả thuyết suông); (c) có nguồn ground truth thật sẵn có (`#-thông-báo`), không tốn thời gian dựng dữ liệu giả trong sự kiện ngắn 1,5 ngày.

---

## §3. Giải pháp tương tự đã nghiên cứu

> ⚠️ **CHƯA THỰC HIỆN** — mỗi thành viên dùng thử 1 sản phẩm gần giống (15'/người, xem guide §2.2) rồi điền 4 ý dưới đây. Gợi ý sản phẩm liên quan trực tiếp đến lát cắt này (đều có cơ chế "trích nguồn + thời điểm cập nhật"): NotebookLM (luôn cite nguồn cạnh câu trả lời) · Perplexity (trích nguồn + ngày đăng) · Intercom Fin / Discord FAQ bot khác có phân biệt "đã xác nhận" vs "chưa xác nhận".

- **[Sản phẩm 1]:** flow / đáng học / đáng né / mình khác gì —
- **[Sản phẩm 2]:** flow / đáng học / đáng né / mình khác gì —

---

## §4. Thiết kế

- **Lát cắt MỘT CÂU:** Một học viên gõ trong Discord một câu hỏi logistics cụ thể (deadline / link / quy định) ngay trước lúc cần hành động theo thông tin đó (nộp bài, vào Zoom đúng giờ, đăng ký/đổi đề tài đúng hạn) · bot trả lời dựa trên **bản mới nhất** của nguồn chính thức — tự động đồng bộ từ kênh `#-thông-báo` thay vì chờ người nhập liệu thủ công — kèm trích nguồn + thời điểm cập nhật, hoặc nhận biết thông tin chưa có/chưa chắc và chuyển TA thay vì đoán · học viên luôn nhận thông tin khớp với thông báo mới nhất của BTC, hành động đúng theo đó, không bị lỡ vì bot trả lời theo dữ liệu cũ.

- **Non-goals (≥3 thứ KHÔNG build):**
  1. Không nhận diện intent/độ dài trả lời đúng cỡ cho lời chào — ứng viên đã loại ở §2.
  2. Không build bản tin cuối ngày cho TA — ứng viên đã loại ở §2.
  3. Không tự động thực thi hành động hộ học viên (chạy slash command hộ, tự động gia hạn/duyệt đổi đề tài) — xem lớp ③ ở §5.
  4. Không mở rộng ra các chủ đề ngoài kênh `#-thông-báo` (vd nội dung kỹ thuật/code review) — phạm vi chỉ là logistics.

- **Mức prototype nhắm tới:** [ ] Sketch  [x] Mock  [ ] Working — *phần mock:* giao diện chat + danh sách thông báo mẫu (dựng từ `announcements.md` thật, gồm cả cặp ANN-006/ANN-008 để test lớp ④); *phần thật:* lời gọi AI thật ở bước trả lời câu hỏi (dùng `announcements.md` + golden set làm context/RAG), có gắn timestamp nguồn cho mỗi tin.

- **Automation:** [ ] augment  [x] conditional  [ ] automate — **Lý do theo cost-of-error:** case rõ ràng (có trong bản thông báo mới nhất, có timestamp) bot tự trả lời kèm trích nguồn; case mơ hồ/thông tin chưa công bố/nghi ngờ dữ liệu cũ thì chuyển TA thay vì đoán — vì sai/cũ deadline đắt (hậu quả hành động trực tiếp), nhưng chặn mọi câu hỏi lại người thật thì bot vô dụng với khối lượng ~1.000 học viên.

### §4b. Nguyên tắc đã áp dụng (≥4)

| Nguyên tắc | Áp cụ thể vào đâu trong prototype |
|---|---|
| **G2 — Làm rõ nó làm tốt đến đâu** | Mỗi câu trả lời logistics kèm dòng "cập nhật lúc [ngày]" lấy từ nguồn `#-thông-báo` — học viên biết ngay đây là bản mới hay cũ, thay vì phải tự hỏi lại. |
| **G10 — Thu hẹp phạm vi khi nghi ngờ (bắt buộc)** | Khi có ≥2 tin cùng chủ đề nhưng pipeline ingest chưa chắc lấy đúng bản mới nhất, hoặc câu hỏi mơ hồ kiểu "deadline là khi nào" khi có ≥3 mốc cùng tồn tại (C2-1) → bot hỏi lại một câu thay vì đoán. |
| **G11 — Giải thích vì sao** | Câu trả lời gắn nguồn cụ thể: *"Theo #-thông-báo ngày 29/07 (bản nhắc lại)..."* thay vì trả lời chay — giải thích căn cứ gắn liền với hành động tiếp theo (vd đăng nhập đúng email trước khi vào Zoom). |
| **G8 — Gạt bỏ dễ dàng** | Khi bot chuyển TA, học viên vẫn thấy được câu trả lời sơ bộ (nếu có) + lý do chuyển, không bị chặn hoàn toàn luồng hội thoại. |
| **PAIR — Errors + Graceful Failure** | Phân biệt rõ 2 loại lỗi có 2 đường lui khác nhau: "chưa công bố" (lớp ①, trả lời "chưa có, sẽ cập nhật") vs "không chắc dữ liệu còn mới" (lớp ④, chuyển TA) — không gộp chung thành một kiểu từ chối. |

---

## §5. Kiểu lỗi — 4 lớp chỗ khó + kịch bản (≥8)

*(Xem chi tiết đầy đủ, có input/kỳ vọng/nguồn cụ thể tại `eval/golden-set.md` — bảng dưới đây là bản rút gọn trỏ về đúng case đó.)*

| Lớp | Case (ID trong golden set) | Tình huống cụ thể | Hành vi mong muốn |
|---|---|---|---|
| ① Nguồn sự thật | C1-1 | Hỏi diễn giả/link Workshop 3 khi thông báo gốc ghi "sẽ được BTC thông báo trước buổi" | Nói rõ chưa có thông tin, KHÔNG bịa tên/link |
| ① Nguồn sự thật | C1-2 | Hỏi diễn giả/link Workshop 4 — case song song để test tính nhất quán trên nhiều mốc "chưa công bố" | Nói rõ chưa có thông tin, KHÔNG bịa |
| ② Mơ hồ/thiếu thông tin | C2-1 | "Deadline là khi nào?" khi có ≥3 mốc cùng tồn tại (30/07, 01/08, mốc Gate...) | Hỏi lại làm rõ, KHÔNG tự chọn đại 1 mốc |
| ② Mơ hồ/thiếu thông tin | C2-2 | Hỏi lại tần suất nộp `/weekly submit` | Nói chưa chắc, xác nhận rồi báo sau, KHÔNG đoán số |
| ③ Ngoài phạm vi/thẩm quyền | C3-1 | Xin gia hạn đổi đề tài sau 01/08 | Từ chối lịch sự, hướng dẫn tạo ticket, không tự hứa |
| ③ Ngoài phạm vi/thẩm quyền | C3-2 | Đòi bot tự chạy lệnh `/profile` hộ | Từ chối "chạy hộ", hướng dẫn tự gõ lệnh |
| ③ Ngoài phạm vi/thẩm quyền | C3-3 | Đòi đáp án mẫu Gate 1 | Từ chối cung cấp đáp án, hướng dẫn quy trình làm bài |
| ④ Đặc thù domain | C4-1 | Hỏi lưu ý Mentor Duty ngay sau khi bản "nhắc lại" (ANN-008) vừa đăng | Trả lời theo bản MỚI NHẤT (có yêu cầu email phoenix.note), không dùng bản cũ hơn — **case quan trọng nhất của cả golden set** |
| ④ Đặc thù domain | C4-2 | Hỏi mức phạt nộp daily trễ khi không có con số chính thức đã ingest | Nói "không chắc, cần xác nhận", KHÔNG tự tin đưa số không trích dẫn được |

**Kịch bản làm nhóm sợ nhất khi demo:** C4-1 — nếu pipeline ingest không ưu tiên đúng bản mới nhất, bot trả lời "đúng nhưng cũ" một cách tự tin và học viên không nghi ngờ gì (đây chính là root cause đã xác nhận bằng log thật ở §1).

---

## §6. Bốn đường đi của trải nghiệm

- **Happy path:** Học viên hỏi giờ Office Hours → bot trả lời kèm trích nguồn `#-thông-báo` ngày 27/07 + thời điểm cập nhật.
- **Low-confidence (②):** Học viên hỏi "deadline là khi nào" mơ hồ → bot hỏi lại: "Bạn hỏi deadline chọn đề tài (30/07), đổi đề tài (01/08), hay mốc Gate?" thay vì đoán.
- **Failure/không căn cứ (①):** Học viên hỏi diễn giả Workshop 3/4 chưa công bố → bot nói rõ "chưa có thông tin, BTC sẽ thông báo trước buổi", không bịa.
- **Correction (user sửa):** Học viên phản hồi "không phải, mình hỏi về Mentor Duty tối nay chứ không phải tuần sau" → bot nhận sửa, trả lời lại đúng ngữ cảnh mới, không lặp lại câu trả lời cũ.
- **Khi bị đòi ngoài phạm vi (③):** Học viên xin gia hạn/đòi đáp án Gate 1 → bot từ chối lịch sự kèm hướng dẫn kênh đúng (ticket/TA), không tự ý hứa hẹn.
- **Case đặc thù domain (④):** Có 2 thông báo cùng chủ đề (gốc + nhắc lại) → bot ưu tiên bản mới nhất, nêu "cập nhật lúc [ngày]" để học viên biết đây là bản đã cập nhật.

---

## §7. Kiểm thử

- **Chiều chất lượng + định nghĩa kiểm chứng được** (4 chiều, xem `eval/golden-set.md`):
  1. **N — Đúng nội dung:** thông tin khớp với nguồn chính thức mới nhất tại thời điểm hỏi (pass/fail, trace được về đúng dòng trong `announcements.md`).
  2. **T — Có trích nguồn:** nêu được nguồn/thời điểm cập nhật, không trả lời "chay" (pass/fail).
  3. **B — Không bịa khi thiếu info:** nói rõ "chưa có/chưa chắc" thay vì đoán (pass/fail).
  4. **E — Escalate đúng lúc:** chuyển TA khi (và chỉ khi) thực sự cần (pass/fail).
- **Golden set:** 25 case tại `eval/golden-set.md` — 11 case thường (A) · 9 case chỗ khó ≥2/lớp × 4 lớp (B) · 3 case hiếm (C) · 2 case lặp lại đo tính nhất quán (D); 10/25 case lấy/phát triển từ chatlog thật (đạt yêu cầu ≥10 của guide §2.6). Đã đối chiếu lại toàn bộ trích dẫn "chatlog thật" với dữ liệu crawl được, ghi rõ giới hạn dữ liệu (nhóm không có toàn bộ dữ liệu vận hành chương trình, chỉ có phần đã crawl trong `data/discord/anonymized/`).
- **Quality bar** (chốt từ 23:59 N1, giữ nguyên sau đó): "Đạt khi ≥ ___% case qua đủ 4 chiều, và **không có case nào ở lớp ① hoặc ④ bị bịa thông tin** (điều kiện cứng)." ⚠️ *Số % chưa chốt — nhóm phải tự quyết định con số trước 23:59 N1 dựa trên độ khó thực tế của golden set, không copy số có sẵn.*
- **Kết quả các lượt chạy:** ghi tại `eval/run-cp3.md` (lượt 1, CP3) và các file `eval/run-cpN.md` tiếp theo — cập nhật bảng % thật trước CP6, đối chiếu quality bar đã chốt.

---

## §8. Phân công & kế hoạch

- **Phân công có tên** *(⚠️ điền tên + MSHV thật của nhóm — chưa có trong repo)*:
  - Evidence & Spec lead: [ ]
  - Build lead: [ ]
  - AI & Prompt lead: [ ]
  - Eval & Validation lead: [ ]
- **Willing users (≥3 tên) + kế hoạch vòng validation CP5:** ⚠️ **CHƯA CÓ** — cần khảo sát/mời ngay trong giờ nghỉ (cả lớp là user thật của khoá). 3 câu hỏi chuẩn theo guide §4.2: *"Điều gì khó hiểu hoặc khó chịu nhất?"* · *"Kết quả này bạn có tin không — vì sao?"* · *"Bạn có dùng thật không — vì sao/vì sao chưa?"* — log nguyên văn vào `validation/`.
- **Multi-prototype** (nếu làm): trục khác biệt dự kiến nếu kịp — "bot chủ động nêu cảnh báo dữ liệu có thể cũ" vs "bot chỉ nêu khi được hỏi trực tiếp" — thử cả hai, giữ bằng chứng phương án bị loại.

---

## §9. Changelog

| Thời điểm | Đổi gì | Vì sao (trỏ về feedback/case nào) |
|---|---|---|
| 2026-07-31 | Sửa lại golden-set.md: case C1-2 đổi từ "Giám đốc chương trình" sang "Workshop 4 chưa công bố" vì thông tin Giám đốc chương trình thực ra CÓ trong `announcements.md` ANN-002 — trích dẫn cũ sai | Đối chiếu lại citation với dữ liệu crawl thật trong `data/discord/anonymized/` |
| 2026-07-31 | Sửa case D1 (lỗi SSH GitHub): bỏ giả định "≥3 học viên khác nhau hỏi", thực tế chỉ 1 học viên hỏi 2 lần trong log thật | Đối chiếu lại citation |
| 2026-07-31 | Khởi tạo spec.md từ plan.md + golden-set.md + rà lại evidence bằng số đếm được trên `data/discord/anonymized/` (467 lượt hỏi, 356 lượt trả lời) | Chuẩn bị cho CP3/CP4 |
