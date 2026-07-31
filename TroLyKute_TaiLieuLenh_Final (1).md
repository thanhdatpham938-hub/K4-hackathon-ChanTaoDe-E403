# Tài liệu lệnh Bot "Trợ lý Kute"

Tổng hợp đầy đủ 22 lệnh — tham số đầu vào & output thực tế

## Hướng dẫn

**Trạng thái hiện tại:**
21/22 lệnh đã có đầy đủ tham số + output thực tế (test trực tiếp trong Discord). 4 lệnh còn tô vàng ở sheet "Danh sách lệnh" (gate submit, rank, ticket close, ticket create, weekly update) mới có tham số, CHƯA có ảnh output — cần chạy thử để bổ sung.

**Cách bổ sung phần còn thiếu:**
Chạy thử lệnh thật trong server, chụp lại kết quả bot trả về (embed/text), rồi cập nhật vào cột "Output / Kết quả trả về" của dòng tương ứng ở sheet "Danh sách lệnh".

**Ephemeral vs Public:**
Trong cột Output có ghi rõ lệnh trả kết quả dạng "Ephemeral" (chỉ người dùng lệnh thấy được) hay "Public" (mọi người trong channel đều thấy) — hữu ích khi hướng dẫn người dùng mới.

---

## Danh sách lệnh

**22/22 lệnh · Cập nhật: 30/07/2026 · Ô tô vàng = còn thiếu output thực tế**

### — Daily / Báo cáo —

#### `/daily`
- **Mô tả:** Nộp daily stand-up của bạn (chỉ dùng trong thread của team)
- **Tham số:**
  - `yesterday` (text) — bắt buộc
  - `today` (text) — bắt buộc
  - `blocker` (text) — tùy chọn (để trống nếu không có)
- **Output:** Embed "✅ Stand-up đã ghi nhận": tên team + người nộp, mục Hôm qua / Hôm nay / Blocker (hiện "Không có" nếu để trống), kèm timestamp.
- **Mục đích:** Ghi nhận tiến độ hàng ngày của thành viên trong team
- **Ghi chú:** Chỉ dùng được trong thread riêng của team

### — Exam —

#### `/exam available`
- **Mô tả:** Xem đề còn slot (bỏ trống code để xem tất cả)
- **Tham số:** `code` (text, tùy chọn — mã đề cần kiểm tra) — tùy chọn, bỏ trống để liệt kê tất cả
- **Output:** Ephemeral (chỉ người dùng thấy). Bỏ trống code: danh sách toàn bộ đề theo Sector (AI20K, AIP, BDSGO...), mỗi đề hiện Mã đề + số slot đã dùng/tổng, chia nhiều trang. Có code cụ thể và còn slot: embed "✅ Đề còn slot" (Mã đề, Tên đề, Slots, gợi ý dùng /exam pick). Đề đã đầy: embed "❌ Đề đã đầy" (Mã đề, Tên đề, Slots 2/2, Sector, Channels đã chọn — có thể hiện "No Access").
- **Mục đích:** Kiểm tra đề thi/dự án nào còn chỗ trống trước khi chọn

#### `/exam pick`
- **Mô tả:** Chọn đề thi cho team
- **Tham số:** `code` (text, bắt buộc — có autocomplete gợi ý danh sách đề) — bắt buộc
- **Output:** Public, ghim thông báo "📌 Team đã chọn đề thi": tên team + người thực hiện, mã đề + tên đề đã chọn, kèm timestamp.
- **Mục đích:** Chốt đề thi/dự án cho team, tránh trùng đề với team khác

#### `/exam view`
- **Mô tả:** Xem đề thi team đang chọn
- **Tham số:** Không có
- **Output:** Public. Embed "🎯 Đề thi của team": Mã đề, Tên đề, Sector, Chọn bởi (mention người chọn), Thời gian (dạng relative, VD "4 days ago").
- **Mục đích:** Xem lại đề đã chốt của team mình

### — Gate —

#### `/gate list`
- **Mô tả:** Liệt kê các gate đang active
- **Tham số:** Không có
- **Output:** Ephemeral. Embed "🎯 Danh sách Gates": mỗi gate hiện trạng thái (chấm màu, VD 🟢 active), mã gate (VD G1), tên gate, XP thưởng (+100 XP), deadline (ngày giờ cụ thể). Cuối embed ghi tổng số gate + guild ID.
- **Mục đích:** Xem các mốc (gate) cần hoàn thành trong khoá học/dự án

#### `/gate status`
- **Mô tả:** Xem trạng thái gate của team mình
- **Tham số:** `gate_key` (text, tùy chọn — mã gate cụ thể, có autocomplete) — tùy chọn, bỏ trống để xem hết
- **Output:** Ephemeral. Bỏ trống gate_key: embed "📋 Gates của [team]" liệt kê trạng thái nộp từng gate (hiện "Team chưa nộp gate nào." nếu chưa nộp gì). Có gate_key: thông báo ngắn dạng "🚩 [team] chưa nộp gate [mã gate]." (hoặc trạng thái đã nộp nếu có).
- **Mục đích:** Kiểm tra tiến độ nộp gate của team trước deadline

#### `/gate submit` 🟡 *(còn thiếu output)*
- **Mô tả:** Nộp gate cho team
- **Tham số:**
  - `gate_key` (chọn từ danh sách) — bắt buộc
  - `link` (text — link deliverable) — bắt buộc
  - `notes` (text — ghi chú thêm cho reviewer) — tùy chọn
- **Output:** Chưa xác nhận (chưa test output thực tế).
- **Mục đích:** Nộp deliverable của 1 gate để reviewer chấm
- **Ghi chú:** Cần bổ sung ảnh output khi có

#### `/gate view`
- **Mô tả:** Xem chi tiết 1 gate (deliverables, XP, deadline)
- **Tham số:** `gate_key` (chọn từ danh sách, bắt buộc) — bắt buộc
- **Output:** Ephemeral. Embed "🎯 Gate [mã] — [tên]": mô tả ngắn gate, XP khi pass (theo member), Deadline (ngày giờ cụ thể), Trạng thái (VD 🟢 Active), danh sách Deliverables đánh số (VD: Brief, PRD, Wireframe/UI Flow, Github Repo AI Log Setup).
- **Mục đích:** Xem chi tiết yêu cầu của 1 gate trước khi làm/nộp

### — Leaderboard —

#### `/leaderboard team`
- **Mô tả:** BXH XP của các thành viên trong 1 team (có phân trang)
- **Tham số:** `team` (text, tùy chọn — tên đội, có autocomplete VD T-001, T-002...) — tùy chọn, mặc định team của bạn
- **Output:** Public. Embed "🏆 BXH Team — [mã team]": xếp hạng thành viên kèm huy chương 🥇🥈🥉 top 3, còn lại đánh số #4, #5...; mỗi dòng: mention — Level — XP. Cuối embed: "Trang x/y • n thành viên". Có nút ◀ Trước / Sau ▶ phân trang. *Lưu ý: nếu xem team khác team mình, có thể chỉ hiện ID số thay vì tên hiển thị đầy đủ.*
- **Mục đích:** So sánh đóng góp XP giữa các thành viên trong cùng 1 team

#### `/leaderboard teams`
- **Mô tả:** BXH XP của các team toàn cohort (có phân trang)
- **Tham số:** Không có
- **Output:** Public. Embed "🏆 BXH Teams — [tên cohort/phase]": xếp hạng toàn bộ team, huy chương 🥇🥈🥉 top 3, còn lại #4, #5...; mỗi dòng: mã team — tổng XP — số thành viên. Cuối embed: "Trang x/y • n team". Có nút ◀ Trước / Sau ▶ phân trang.
- **Mục đích:** Xem thứ hạng team mình so với toàn cohort

#### `/leaderboard users`
- **Mô tả:** BXH XP của các thành viên (top toàn server)
- **Tham số:** Không có
- **Output:** Public. Embed "🏆 BXH [tên cohort/phase]": top 10 thành viên #1-#10 (không có huy chương, chỉ số thứ tự), mỗi dòng: mention — Level — XP. Không thấy nút phân trang. *Lưu ý: có thể hiện ID số thay vì tên hiển thị đầy đủ.*
- **Mục đích:** Xem cá nhân xuất sắc nhất toàn server theo XP

### — Team —

#### `/myteam members`
- **Mô tả:** Xem danh sách thành viên team
- **Tham số:** Không có
- **Output:** Ephemeral. Embed "📋 [mã team]": danh sách thành viên đánh số kèm mention Discord + GitHub username tương ứng, cùng GitHub Repo (link/tên), Forum (link kênh thread team), Member Count.
- **Mục đích:** Xem nhanh thông tin & liên hệ các thành viên trong team

#### `/myteam rank`
- **Mô tả:** Xem combo: hạng team trong cohort + hạng bạn trong team + hạng toàn server
- **Tham số:** Không có
- **Output:** Ephemeral. Embed "📊 Hạng tổng hợp — [tên người dùng]" (kèm avatar): Team, Hạng cohort (#x/tổng), Tổng XP team + số thành viên, Hạng trong team (#x/tổng), Hạng toàn server (#x), XP cá nhân + Level.
- **Mục đích:** Xem nhanh toàn bộ vị trí xếp hạng cá nhân + team trong 1 lệnh

#### `/rank` 🟡 *(còn thiếu output)*
- **Mô tả:** Xem hạng XP
- **Tham số:**
  - `user` (chọn user, tùy chọn — mặc định: bạn)
  - `by-team` (boolean, tùy chọn — xem hạng trong team thay vì toàn server)
  - `team` (text, tùy chọn — xem hạng của 1 team trong cohort)
  - Tất cả tùy chọn
- **Output:** Chưa xác nhận (chưa test output thực tế).
- **Mục đích:** Tra cứu hạng XP linh hoạt theo user/team/toàn server
- **Ghi chú:** Cần bổ sung ảnh output khi có

### — Ticket —

#### `/ticket close` 🟡 *(còn thiếu output)*
- **Mô tả:** Close this ticket thread
- **Tham số:** `reason` (text, tùy chọn — lý do đóng ticket) — tùy chọn
- **Output:** Chưa xác nhận (chưa test output thực tế).
- **Mục đích:** Đóng thread hỗ trợ khi vấn đề đã giải quyết
- **Ghi chú:** Cần bổ sung ảnh output khi có

#### `/ticket create` 🟡 *(còn thiếu output)*
- **Mô tả:** Create a support ticket
- **Tham số:**
  - `subject` (text — tiêu đề ngắn gọn)
  - `type` (chưa rõ options)
  - `description` (text)
  - Chưa xác định rõ (chưa thấy tooltip đầy đủ)
- **Output:** Chưa xác nhận (chưa test output thực tế).
- **Mục đích:** Tạo thread yêu cầu hỗ trợ
- **Ghi chú:** Cần bổ sung ảnh output + chi tiết field "type" khi có

### — User —

#### `/userinfo`
- **Mô tả:** Show user information
- **Tham số:** `user` (chọn user, tùy chọn — "User to look up") — tùy chọn
- **Output:** Public. Embed hiện tên user (kèm avatar): ID, Created (ngày tạo tài khoản Discord), Bot (Yes/No), Joined (ngày vào server), Nickname (None nếu không đặt), Roles.
- **Mục đích:** Tra cứu nhanh thông tin tài khoản Discord của 1 thành viên

### — Weekly —

#### `/weekly history`
- **Mô tả:** Xem lịch sử nộp báo cáo tuần
- **Tham số:** Không có
- **Output:** Ephemeral. Embed "📋 Lịch sử Mentor Duty — [team]": danh sách các tuần đã nộp (✅ Tuần x — nộp [ngày]), mục "📈 Chuỗi nộp liên tiếp" (streak, đơn vị tuần).
- **Mục đích:** Theo dõi độ đều đặn nộp báo cáo tuần của team

#### `/weekly submit`
- **Mô tả:** Nộp báo cáo tuần cho team
- **Tham số:**
  - `done` (text, bắt buộc — đã hoàn thành gì, tối thiểu 100 ký tự) — bắt buộc (≥100 ký tự)
  - `doing` (text — đang làm gì) — chưa xác nhận rõ bắt buộc hay không
  - `blocked` (text — vướng mắc) — chưa xác nhận rõ bắt buộc hay không
  - `link` (text — link code/demo) — chưa xác nhận rõ bắt buộc hay không
  - `questions` (text — câu hỏi cho coach) — chưa xác nhận rõ bắt buộc hay không
- **Output:** Public. Embed "✅ Mentor Duty [ngày] đã nộp": tên team + người nộp đã nộp báo cáo mentor duty thứ [số] [ngày].
- **Mục đích:** Nộp báo cáo tiến độ tuần (mentor duty) cho team
- **Ghi chú:** Nghĩa 5 field xác nhận chéo qua output của /weekly view

#### `/weekly suggest`
- **Mô tả:** Gợi ý "Done" từ daily standup trong tuần
- **Tham số:** Không có
- **Output:** Ephemeral. Embed "💡 Gợi ý 'Done' từ Daily Standup — Tuần x": tên team, tổng hợp toàn bộ nội dung "Hôm nay" mà từng thành viên đã nộp qua /daily trong tuần, group theo ngày (mention: nội dung). Ghi chú cuối: "Tổng hợp từ /daily submissions trong tuần — dùng làm tham khảo cho field Done."
- **Mục đích:** Hỗ trợ điền nhanh field "done" của /weekly submit bằng cách tổng hợp sẵn từ các /daily đã nộp trong tuần

#### `/weekly update` 🟡 *(còn thiếu output)*
- **Mô tả:** Chỉnh sửa báo cáo tuần đã nộp
- **Tham số:**
  - `done` (text — tối thiểu 100 ký tự)
  - `doing` (text)
  - `blocked` (text)
  - `link` (text)
  - `questions` (text)
  - Giống cấu trúc /weekly submit — chưa xác nhận rõ bắt buộc/tùy chọn từng field
- **Output:** Chưa xác nhận (chưa test output thực tế).
- **Mục đích:** Sửa lại báo cáo tuần đã nộp trước đó (VD bổ sung link, sửa nội dung)
- **Ghi chú:** Cần bổ sung ảnh output khi có

#### `/weekly view`
- **Mô tả:** Xem báo cáo tuần của team mình
- **Tham số:**
  - `week` (tùy chọn — tuần cụ thể, mặc định: tuần hiện tại)
  - `duty` (tùy chọn — mã buổi duty: 0=CN, 3=T4, 6=T7, mặc định: buổi gần nhất)
  - Tất cả tùy chọn
- **Output:** Public. Embed "📋 Mentor Duty — Tuần x — [team]" gồm 5 mục: ✅ Done, 🛠️ Doing, 🚧 Blocked, 🔗 Link code/demo, ❓ Câu hỏi cho Coach — cuối cùng ghi "Nộp bởi • [ngày giờ]".
- **Mục đích:** Xem lại nội dung báo cáo tuần đã nộp của team
