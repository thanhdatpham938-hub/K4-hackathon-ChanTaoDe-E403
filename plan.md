# Plan Mini Hackathon — Hướng B: Trợ lý Học viên (Discord)

**Nhóm:** 5 thành viên · **Format:** SPEC → Prototype → Demo (1,5 ngày)

---

## 1. Lát cắt (chốt tại CP1, cập nhật sau khi có evidence + xác định hướng build cụ thể)

> **Một học viên** · **một việc**: gõ trong Discord một câu hỏi logistics cụ thể (deadline / link / quy định) ngay trước lúc cần hành động theo thông tin đó (nộp bài, vào Zoom đúng giờ, đăng ký/đổi đề tài đúng hạn) · **một quyết định AI**: trả lời dựa trên bản mới nhất của nguồn chính thức — được **tự động đồng bộ từ kênh #-thông-báo (chung)** thay vì chờ người nhập liệu thủ công — kèm trích nguồn + thời điểm cập nhật, hoặc nhận biết thông tin chưa có/chưa chắc và chuyển TA thay vì đoán · **một kết quả**: học viên luôn nhận thông tin khớp với thông báo mới nhất của BTC, hành động đúng theo đó, không bị lỡ vì bot trả lời theo dữ liệu cũ.

**Hướng build:** không dựng bot từ đầu — kế thừa nền kiến thức + hành vi đã có của **Trợ lý Kute**, bổ sung một pipeline ingest kênh `#-thông-báo` (`data/discord/Thông báo chung.pdf` là ảnh chụp tham khảo cấu trúc thật của kênh này) làm nguồn cập nhật tự động, và siết lại quyết định AI trung tâm để nó biết phân biệt "đã đồng bộ, có nguồn mới" vs "chưa có / có thể đã cũ".

**Ứng viên đã cân nhắc và loại (giữ trong spec §2):**
- Nhận diện intent (chào hỏi / hỏi bài / hỏi logistics) để trả lời đúng cỡ
- Bản tin cuối ngày cho TA (câu hỏi tồn, chủ đề hỏi nhiều nhất)

**Lý do chọn:** cost-of-error rõ nhất (trả lời sai/cũ deadline gây hậu quả trực tiếp — nộp trễ, lỡ Zoom); có nguồn ground truth THẬT sẵn có (kênh `#-thông-báo`, không cần tự dựng "nguồn chính thức mini" nữa — xem §5); và trực tiếp giải quyết root cause đã xác nhận ở §7b (độ trễ cập nhật do nhập liệu thủ công), không phải giả thuyết suông.

---

## 2. Phân công 4 người

| Vai trò | Việc chính |
|---|---|
| **Evidence & Spec lead** | Quan sát/mining Discord thật — đọc 30-50 tin nhắn trước, đếm pattern sau; khảo sát ≥20 người ngoài nhóm; viết spec.md dựa trực tiếp trên evidence tự mình thu thập |
| **Build lead** | Dựng flow bot/mock (v0, Lovable, hoặc Claude Code nếu có kỹ thuật) + mock nguồn kênh `#-thông-báo` để test ingest |
| **AI & Prompt lead** | Viết prompt, tích hợp AI call thật, xây pipeline đồng bộ từ `#-thông-báo` (đọc tin mới → cập nhật knowledge + gắn timestamp nguồn), xử lý case chuyển TA khi thiếu/chưa chắc |
| **Eval & Validation lead** | Xây golden set, chạy đo, giữ bảng % qua các lượt; tổ chức vòng validation CP5, chuẩn bị slide + demo script |

> Lưu ý: mọi người phải tự giải thích được phần mình làm — TA hỏi ngẫu nhiên ở CP5 (vibe-coding rule: không giải thích được = 0 điểm phần đó). Với 4 người, mỗi người gánh 2 mảng việc trước đây tách riêng — Evidence & Spec lead và Eval & Validation lead cần chủ động đồng bộ với Build/AI lead thường xuyên hơn để spec.md và golden set luôn khớp với những gì đang thực sự được build, không lệch pha.

---

## 3. Timeline theo 6 mốc (giờ Khoá 4)

| Mốc | Giờ | Việc cụ thể |
|---|---|---|
| **CP1 · Canvas** | 15:00 N1 | Evidence lead vào ngay kênh Discord khoá, đọc 30-50 tin nhắn thật, phân loại thô (chào hỏi / hỏi bài / hỏi logistics / spam). Cả nhóm chốt Canvas 7 dòng. |
| **CP2 · Bấm được** | 17:00 N1 | Build lead dựng giao diện chat mock (data giả), flow bấm hết được: hỏi → phân loại → trả lời/chuyển TA. Chưa cần AI thật. |
| **CP3 · AI thật + đo lượt đầu** | 10:30 N2 | AI & Prompt lead gắn AI call thật vào quyết định trung tâm. Eval lead chạy golden set lượt 1, ghi bảng %. |
| **CP4 · Chốt tiến độ (hạn cứng spec.md)** | 12:00 N2 | Evidence đạt chuẩn A/B, bảng impact 3 ứng viên, ≥4 nguyên tắc HAX/PAIR có vị trí áp dụng, 4 lớp chỗ khó + ≥8 kịch bản, quality bar bằng %. |
| **CP5 · Validation + dry run** | 14:00 N2 | Validation ≥5 người thật ngoài nhóm test bot, log nguyên văn. Dry run bấm giờ. |
| **CP6 · Demo** | 15:00 N2 | 1 case chuẩn + 1 case khó (câu hỏi mơ hồ về deadline) chạy live + Q&A. |

---

## 4. Bốn lớp chỗ khó — cụ thể hoá cho Discord Assistant

| Lớp | Ví dụ cụ thể |
|---|---|
| ① Nguồn sự thật | Học viên hỏi "địa điểm/link Workshop 3" khi thông báo gốc ghi rõ *"sẽ được BTC thông báo trước buổi"* — tức CHƯA công bố. Bot phải phân biệt "chưa có tin" với "không tìm thấy trong DB" và không bịa link. |
| ② Mơ hồ / thiếu thông tin | "Deadline là khi nào?" khi kênh thông báo có nhiều mốc cùng lúc (hạn chọn đề tài 30/07, hạn hỗ trợ đổi đề tài 01/08, mốc Gate...) — bot hỏi lại "deadline nào: chọn đề tài hay Gate?" hay đoán liều 1 mốc? |
| ③ Ngoài phạm vi / thẩm quyền | Học viên xin gia hạn quá hạn hỗ trợ đổi đề tài (sau 01/08, BTC đã tuyên bố ngừng hỗ trợ) — bot từ chối thế nào mà vẫn hữu ích (hướng dẫn tạo ticket thay vì tự ý hứa hẹn)? |
| ④ Đặc thù domain — dữ liệu đã "cũ" do đính chính | Kênh `#-thông-báo` có case BTC đăng lại/nhắc lại cùng chủ đề (vd. lịch Mentor Duty được nhắc lại kèm lưu ý mới "phải đăng nhập Zoom bằng email đã đăng ký trên phoenix.note"). Nếu bot chỉ lưu bản đầu, học viên nhận thông tin thiếu — lỗi nặng, cần test kỹ nhất việc bot có ưu tiên bản **mới nhất** khi có 2 thông báo trùng chủ đề. |

Mỗi lớp cần ≥2 case trong golden set (≥8 kịch bản tổng, theo rubric R3).

---

## 5. Golden set (≥20 case)

Không cần tự dựng "nguồn chính thức" giả nữa — kênh `#-thông-báo` (chung) là **nguồn chính thức thật** của khoá, đã có cấu trúc rõ (ngày/giờ, mốc deadline, link, ghi chú). Dùng trực tiếp nội dung kênh này làm ground truth để chấm bot đúng/sai/bịa. Một số mốc thật đã đọc được, dùng làm hạt giống cho case "thường":

- Hạn chọn & đăng ký đề tài: **Thứ Năm 30/07/2026**; hạn hỗ trợ đổi đề tài: hết tối **Thứ Bảy 01/08/2026**, sau đó BTC không hỗ trợ đổi nữa
- Lịch cố định hàng tuần: Office Hours Thứ 2 & Thứ 6 (20h, kênh Office Hours), Mentor Duty Thứ 4 & Thứ 7 (20h, Zoom), Workshop Thứ 5 & Chủ Nhật (20h)
- Cú pháp đặt tên chuẩn Zoom/Discord: `Mã nhóm – Mã đội – Họ và tên` (vd `G01 – T001 – Nguyễn Văn An`)
- Case "chưa công bố": nội dung diễn giả/link workshop cụ thể "sẽ được BTC thông báo trước buổi" — đúng ra bot phải trả lời "chưa có, sẽ cập nhật", không đoán

**Cơ cấu case:**
- 8-10 case thường (hỏi logistics rõ ràng, có trong kênh thông báo) — bot phải trả lời đúng, có trích nguồn + thời điểm đăng
- ≥2 case/lớp trong 4 lớp chỗ khó (8 case, xem §4 — ưu tiên case "thông tin chưa công bố" và case "có bản đính chính/nhắc lại")
- 2-4 case hiếm (câu hỏi ngoài phạm vi, câu hỏi troll)
- ≥10 case nên lấy từ tin nhắn thật quan sát được trong Discord (không tự bịa)

---

## 6. Automation & rủi ro đặc thù

- **Mức đề xuất:** Conditional — case rõ ràng (có trong bản thông báo mới nhất) bot tự trả lời kèm trích nguồn + ngày đăng; case mơ hồ/rủi ro cao/thông tin chưa công bố chuyển TA.
- **Cơ chế đồng bộ (phần mới):** bot theo dõi kênh `#-thông-báo`, mỗi tin nhắn mới từ BTC được ingest kèm timestamp; khi 2 tin cùng chủ đề (thông báo gốc + bản "nhắc lại"/đính chính), bot ưu tiên bản **mới nhất** làm câu trả lời và có thể nêu "cập nhật lúc [ngày]" để học viên biết đây là bản mới. Đây là cách trực tiếp giải quyết painpoint "đúng nhưng cũ" ở §7b — không phải tính năng phụ.
- **Lý do (cost-of-error):** sai/cũ deadline đắt (nộp trễ, lỡ mốc đổi đề tài), nhưng chặn mọi câu hỏi lại người thật thì bot vô dụng.
- **Rủi ro đặc thù cần né:**
  1. Không mining thật mà tự bịa câu hỏi — evidence phải đến từ quan sát Discord thật (đã làm, xem §7) + khảo sát ≥20 người.
  2. Nhầm "chưa công bố" (đúng, nội dung đang chờ BTC cập nhật) với "không tìm thấy" (có thể do lỗi ingest) — hai trường hợp cần hai cách trả lời khác nhau, gộp chung sẽ khiến bot hoặc bịa hoặc từ chối oan.
  3. Đồng bộ kênh thông báo không đồng nghĩa hết rủi ro cũ — nếu pipeline ingest lỗi/trễ, bot vẫn có thể trả lời sai mà tưởng là mới; cần eval lead test cả case "vừa có thông báo mới, hỏi ngay sau đó" để đo độ trễ ingest thực tế.

---

## 7. Painpoint giả thuyết — đã xác nhận bằng log thật (30/07, 5 đoạn chat, server AI20K Build Phase, bot "Trợ lý Kute")

*(Nguồn: log hội thoại thật đọc từ `data/discord/` trong phạm vi khoá — theo đúng quy định "chỉ trình bày insight đã ẩn danh, không xuất raw chat hay dữ liệu cá nhân". Bảng dưới đây không chứa tên học viên/TA, chỉ mô tả pattern hành vi. Link OAuth mời bot vào server KHÔNG chứa dữ liệu hành vi, không dùng được làm bằng chứng.)*

**Vận hành thật của bot (quan sát được, không phải giả thuyết):** Trợ lý Kute tự động trả lời real-time, nhưng kiến thức nền (deadline, link, quy định) do **con người nhập liệu thủ công** — không có pipeline tự động đồng bộ từ nguồn chính thức. Đây là gốc rễ của nhiều painpoint dưới đây.

### 7a. Giả thuyết cũ — đối chiếu với evidence thật

| Giả thuyết ban đầu | Trạng thái | Ghi chú từ log thật (ẩn danh) |
|---|---|---|
| Bot trả lời sai/bịa deadline hoặc link khi không chắc | **Sửa lại** — không thấy case bịa sai rõ ràng, nhưng thấy bot **trả lời mơ hồ, không trích nguồn cụ thể** (mô tả quy trình thay vì cho giờ/ngày cụ thể; hedge kiểu "tuỳ track" cho câu hỏi có/không rõ ràng) | Painpoint thật là **thiếu trích dẫn nguồn**, không phải bịa số liệu |
| Bot không phân biệt chào hỏi/tin rác với câu hỏi thật | **Xác nhận đúng** | Lời chào ngắn và câu đùa đều nhận full template giới thiệu dài |
| Bot không biết khi nào nên chuyển TA — cứ cố trả lời mọi thứ | **Sửa lại** — bot ĐÃ có cơ chế tag Mod khi không chắc, làm khá tốt ở nhiều case | Vấn đề là **áp dụng không nhất quán**: cùng dạng câu hỏi mơ hồ, lúc escalate đúng, lúc đoán liều |
| Câu hỏi lặp lại nhiều nhưng TA không có view tổng hợp | **Xác nhận mạnh nhất** | Cùng một câu hỏi setup/deadline được hỏi lặp lại ≥4 lần bởi nhiều học viên khác nhau, người thật phải trả lời thủ công lặp đi lặp lại |

### 7b. Giả thuyết mới — phát sinh từ đặc điểm "nhập liệu thủ công"

| Giả thuyết mới | Vì sao đáng quan tâm | Cách xác nhận nhanh |
|---|---|---|
| **Độ trễ cập nhật là nguồn lỗi lớn nhất** — khi deadline/link chính thức đổi, bot vẫn trả lời tự tin theo dữ liệu cũ tới khi có người thủ công sửa lại. "Đúng nhưng cũ" nguy hiểm hơn "sai rõ ràng" vì học viên không nghi ngờ | Nếu chọn cost-of-error deadline, đây mới là kịch bản gây hậu quả thật, không phải bot bịa từ đầu | Hỏi Mod/TA: sau khi có thông báo chính thức mới, mất bao lâu để bot "biết"? Có case nào Mod phải đính chính câu trả lời cũ của bot không? |
| **Bot không có tín hiệu tự nhận biết câu trả lời đang cũ** — dữ liệu nguồn không gắn timestamp/version, nên câu trả lời "cũ nhưng tự tin" và "mới và đúng" trông giống hệt nhau với học viên | Ảnh hưởng trực tiếp thiết kế quyết định AI trung tâm: ngưỡng "không chắc → chuyển TA" hiện chỉ dựa vào việc bot có tìm thấy thông tin hay không, chưa tính thông tin đó còn hiệu lực không | Kiểm tra dữ liệu nguồn bot đang dùng có trường ngày cập nhật/version không |
| **Không có pipeline chuẩn hoá để đưa tin mới vào bot** — người nhập liệu tự nhớ cập nhật thủ công, dễ quên/nhầm kênh, tạo khoảng trống giữa "thông báo đã ra" và "bot đã biết" | Painpoint ở phía vận hành (Mod/TA), không chỉ học viên — góc nhìn thứ hai cho impact analysis | Hỏi người phụ trách cập nhật bot: cập nhật ở đâu, có bước review trước khi publish không |

**Tác động tới lát cắt (§1):** cost-of-error rõ nhất không phải "bot tự bịa deadline" (hiếm gặp trong log thật) mà là **"bot trả lời đúng-nhưng-cũ một cách tự tin, và không nhất quán trong việc nhận biết khi nào nên chuyển TA"** — cả hai bắt nguồn từ việc nguồn chính thức được nạp thủ công, không có version/độ mới đi kèm. Cân nhắc điều chỉnh câu lát cắt ở §1 để phản ánh đúng root cause này trước khi chốt spec.md.

---

## 8. Ba rủi ro chung cần né (theo rubric)

1. **Chọn pain chung chung** ("mọi người thấy bất tiện") — phải cụ thể ai/làm gì/vướng đâu/hậu quả gì.
2. **Golden set toàn case dễ** — TA sẽ kiểm độ phủ 4 lớp chỗ khó.
3. **Đổi quality bar sau khi thấy kết quả thấp** — bar chốt từ 23:59 N1, không đạt vẫn được điểm nếu phân tích được nguyên nhân, nhưng sửa số liệu sẽ bị loại điểm.