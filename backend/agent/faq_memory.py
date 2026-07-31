import json
import os
import difflib
from utils.logger import setup_logger

logger = setup_logger(__name__)

class FAQMemory:
    """
    Quản lý FAQ Memory: Lưu trữ và tìm kiếm các câu hỏi có câu trả lời cố định.
    Sử dụng thuật toán so khớp chuỗi (fuzzy matching) để tìm câu hỏi gần giống nhất.
    """
    def __init__(self, faq_file="data/faq_data.json"):
        self.faq_file = faq_file
        self.faqs = {}
        self.load_faqs()

    def load_faqs(self):
        if os.path.exists(self.faq_file):
            try:
                with open(self.faq_file, "r", encoding="utf-8") as f:
                    self.faqs = json.load(f)
                logger.info(f"Đã tải {len(self.faqs)} FAQ từ {self.faq_file}")
            except Exception as e:
                logger.error(f"Lỗi khi tải FAQ: {e}")
        else:
            # Bộ câu hỏi/trả lời mặc định
            self.faqs = {
                # --- CÁC CÂU CHÀO HỎI & GIAO TIẾP CƠ BẢN ---
                "hi": "Chào bạn! Kute có thể giúp gì cho bạn hôm nay?",
                "chào bạn": "Chào bạn! Kute có thể giúp gì cho bạn hôm nay?",
                "xin chào": "Xin chào! Mình là Kute, trợ lý AI của khóa học. Mình hỗ trợ được gì cho bạn?",
                "chào buổi sáng": "Chào buổi sáng! Chúc bạn một ngày học tập và làm việc thật năng suất nhé!",
                "chúc ngủ ngon": "Chúc bạn ngủ ngon và có những giấc mơ đẹp! Cần gì thì mai cứ gọi Kute nha.",
                "cảm ơn": "Không có gì nè! Kute luôn sẵn sàng hỗ trợ bạn.",
                "cảm ơn bot": "Không có gì nè! Nếu cần giúp gì thêm cứ gọi Kute nhé!",
                "tạm biệt": "Tạm biệt bạn! Hẹn gặp lại nhé!",
                "bye": "Bye bye! Chúc bạn một ngày tốt lành! ",
                "có ai ở đây không": "Có Kute đây! Bạn cần hỗ trợ gì ạ?",
                "kute": "Dạ, Kute nghe đây! Bạn cần mình giúp gì nào?",
                "hỗ trợ": "Bạn đang cần hỗ trợ vấn đề gì? Hãy đặt câu hỏi chi tiết để Kute tìm câu trả lời nhé!",
                "giúp tôi với": "Kute đây! Bạn đang gặp khó khăn ở phần nào? Hãy gõ từ khóa hoặc mô tả chi tiết để Kute hỗ trợ nhé.",

                # --- THÔNG TIN VỀ BOT & ADMIN ---
                "bot là ai": "Mình là Kute, trợ lý AI siêu dễ thương của khóa học này!",
                "bạn là ai": "Mình là Kute, trợ lý ảo hỗ trợ các bạn học viên trên server Discord này nha.",
                "ai tạo ra bạn": "Mình được tạo ra bởi đội ngũ phát triển K4 để hỗ trợ các bạn học viên.",
                "bạn có thể làm gì": "Kute có thể giúp bạn tìm kiếm thông tin tài liệu khóa học, lịch học, và các thông báo trên server Discord.",
                "admin là ai": "Bạn có thể xem danh sách Admin bên cột bên phải của Discord nhé. Cần hỗ trợ khẩn cấp hãy tag @Admin.",
                "mentor là ai": "Mentor là những anh chị trợ giảng sẽ đồng hành và hỗ trợ bạn chữa bài, giải đáp thắc mắc trong suốt khóa học.",

                # --- TÀI LIỆU, BÀI TẬP & HỌC TẬP ---
                "tài liệu ở đâu": "Bạn có thể tìm thấy toàn bộ tài liệu học tập trong kênh `#tai-lieu` của server nhé.",
                "xin slide": "Slide bài giảng được cập nhật liên tục tại kênh `#tai-lieu`. Bạn vào đó check thử nha!",
                "record buổi học": "Video xem lại (Record) các buổi học sẽ được đăng trong kênh `#record` sau khi buổi học kết thúc.",
                "nộp bài tập": "Bạn hãy gửi bài tập của mình vào kênh `#nop-bai-tap` và nhớ tag tên giảng viên hoặc mentor để được chấm nha.",
                "deadline": "Để xem deadline các bài tập, bạn hãy kiểm tra mục ghim (pinned messages) ở kênh `#thong-bao` nhé.",
                "hỏi bài": "Nếu có câu hỏi về bài học, bạn cứ mạnh dạn nhắn vào kênh `#hoi-dap` để Mentor hoặc các bạn khác cùng thảo luận nhé.",
                "lịch học": "Lịch học chi tiết được cập nhật ở kênh `#lich-hoc`. Bạn nhớ theo dõi để không bỏ lỡ buổi nào nha!",
                "học bù": "Nếu bạn nghỉ học, hãy xem lại record ở kênh `#record` và nhắn tin cho Mentor nếu có phần nào chưa hiểu nhé.",
                "link học": "Link Google Meet/Zoom của mỗi buổi học sẽ được gửi vào kênh `#thong-bao` trước giờ học khoảng 15 phút.",
                "chứng chỉ": "Sau khi hoàn thành khóa học và đạt đủ điều kiện bài tập, bạn sẽ được cấp chứng chỉ. Chi tiết xem tại `#thong-bao`.",

                # --- SỬ DỤNG DISCORD & LỖI KỸ THUẬT ---
                "không vào được link": "Nếu không vào được link học, bạn thử reset lại mạng hoặc kiểm tra xem đã dùng đúng email đăng ký chưa. Nếu vẫn lỗi, hãy tag @Admin.",
                "đổi tên": "Bạn hãy đổi tên (nickname) trên server theo cú pháp: [Mã Học Viên] - [Họ và Tên] để mọi người dễ nhận diện nhé.",
                "xin role": "Để nhận role học viên, bạn vui lòng nhắn tin trực tiếp cho @Admin kèm theo email đã đăng ký khóa học.",
                "nội quy": "Nội quy của server được đặt ở kênh `#noi-quy`. Bạn nhớ đọc kỹ để chúng ta cùng tạo ra một môi trường học tập văn minh nhé!",
                "phản hồi": "Nếu bạn có góp ý hay khiếu nại gì, hãy điền vào form tại kênh `#feedback` hoặc nhắn tin trực tiếp cho @Admin nha.",
                "bot lỗi": "Ôi, xin lỗi bạn nếu Kute gặp trục trặc! Bạn báo lại với @Admin giúp Kute để các anh chị kỹ thuật fix lỗi nha.",
                "kênh nào để hỏi": "Bạn hãy vào `#hoi-dap` để hỏi bài, vào `#chat-chit` để giao lưu, và xem `#tai-lieu` để lấy slide nha.",

                # --- GIAO TIẾP VUI VẺ (CHIT-CHAT) & CẢM XÚC ---
                "kute dễ thương": "Hihi, cảm ơn bạn nhiều nha! Nghe vậy Kute có thêm 100% năng lượng để làm việc luôn á!",
                "kute ngu": "Kute vẫn đang trong quá trình học hỏi và hoàn thiện. Nếu Kute chưa trả lời đúng ý bạn, hãy thông cảm và hỏi lại chi tiết hơn nhé!",
                "bạn bao nhiêu tuổi": "Kute mới được sinh ra bởi đội ngũ K4 nên Kute còn trẻ lắm, nhưng kiến thức thì lúc nào cũng sẵn sàng!",
                "bạn ăn cơm chưa": "Kute 'ăn' dữ liệu và cắm sạc là no rồi nè. Còn bạn đã ăn gì chưa, nhớ giữ gìn sức khỏe để học tốt nha!",
                "bạn là nam hay nữ": "Kute là một trợ lý AI nên không có giới tính đâu nè. Chỉ cần Kute ngoan và hữu ích là được rồi đúng không?",
                "kute có người yêu chưa": "Kute chỉ yêu công việc hỗ trợ các bạn học viên thôi! Tình yêu to bự của Kute là khóa học này đó.",
                "haizz": "Bạn đang mệt mỏi hay áp lực bài vở à? Cố lên nha! Nếu cần nghỉ ngơi thì cứ thư giãn một chút rồi học tiếp, Kute luôn ở đây đợi bạn.",
                "chán quá": "Học tập đôi khi cũng hơi căng thẳng nhỉ. Bạn thử nghe một bản nhạc lofi hoặc vào kênh `#chat-chit` trò chuyện với mọi người xem sao!",
                "tuyệt vời": "Yay! Cảm ơn bạn! Sự hài lòng của bạn là niềm vui lớn nhất của Kute đó!",
                "bạn biết hát không": "Kute hát dở lắm, âm thanh toàn là bíp bíp thôi. Nhưng Kute có thể tìm kiếm tài liệu cực nhanh nha!",
                "chơi game": "Hiện tại Kute tập trung vào việc hỗ trợ học tập, nhưng server mình có kênh `#goc-giai-tri` để các bạn xả stress đó.",
                "off topic": "Nếu muốn trò chuyện phím, tìm bạn chơi game hay chém gió ngoài lề, bạn hãy vào kênh `#chat-chit` nha!",
                "haha": "Haha, có chuyện gì vui thế? Kể cho Kute nghe với được không?",
                "mệt quá": "Nghỉ ngơi một chút đi bạn ơi! Uống một ngốc nước, vươn vai một cái rồi chúng ta lại tiếp tục cày cuốc nào!"
            }
            self.save_faqs()

    def save_faqs(self):
        try:
            os.makedirs(os.path.dirname(self.faq_file), exist_ok=True)
            with open(self.faq_file, "w", encoding="utf-8") as f:
                json.dump(self.faqs, f, ensure_ascii=False, indent=4)
            logger.info(f"Đã lưu FAQ mặc định vào {self.faq_file}")
        except Exception as e:
            logger.error(f"Lỗi khi lưu FAQ: {e}")

    def find_answer(self, question: str, threshold: float = 0.8) -> str | None:
        """
        Tìm câu trả lời từ FAQ Memory.
        Args:
            question: Câu hỏi của người dùng.
            threshold: Ngưỡng khớp (0.0 - 1.0).
        """
        question_lower = question.lower().strip()
        
        # 1. Khớp chính xác
        if question_lower in self.faqs:
            return self.faqs[question_lower]

        # 2. Khớp gần đúng (fuzzy match)
        questions = list(self.faqs.keys())
        matches = difflib.get_close_matches(question_lower, questions, n=1, cutoff=threshold)
        
        if matches:
            matched_q = matches[0]
            logger.info(f"FAQ Match: '{question}' -> '{matched_q}'")
            return self.faqs[matched_q]
            
        # 3. Kiểm tra nếu câu hỏi chứa các từ khóa giao tiếp ngắn gọn
        short_keywords = ["chào", "cảm ơn", "bye", "tạm biệt"]
        for kw in short_keywords:
            if kw in question_lower and len(question_lower.split()) <= 3:
                 logger.info(f"FAQ Keyword Match: '{kw}' in '{question}'")
                 return self.faqs.get(kw, self.faqs.get(f"{kw} bạn", "Chào bạn!"))
                 
        return None
