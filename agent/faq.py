"""
💬 FAQ Memory — Trả lời nhanh cho câu chào hỏi/xã giao đơn giản.

Những câu như "hi", "hello", "chào", "cảm ơn", "tạm biệt"... không cần đi qua
Router (gọi Gemini để phân loại) hay Tool/RAG — trả lời ngay từ 1 bảng tra cứu
nhỏ, vừa nhanh vừa không tốn quota Gemini. Câu hỏi thật sự về nội dung khoá
học/dự án vẫn đi qua pipeline đầy đủ như cũ.

Cách dùng:
    from agent.faq import match_faq
    answer = match_faq("hi")  # -> GREETING_MESSAGE
    answer = match_faq("Lịch khai giảng khi nào?")  # -> None (không khớp FAQ)
"""

import re

from config.prompts import GREETING_MESSAGE

_THANKS_MESSAGE = "Không có gì đâu, mình luôn sẵn sàng giúp bạn! 😊"
_BYE_MESSAGE = "Tạm biệt bạn! Cần gì cứ quay lại tag mình nhé 👋"
_INTRO_MESSAGE = (
    "🤖 Mình là AI Agent hỗ trợ Discord, có thể trả lời câu hỏi, tra cứu thông tin "
    "và hỗ trợ thành viên trong máy chủ."
)

_HELP_MESSAGE = (
    "📚 Mình có thể:\n"
    "- Trả lời câu hỏi\n"
    "- Tra cứu thông tin từ Discord\n"
    "- Tóm tắt nội dung\n"
    "- Hỗ trợ tìm kiếm tài liệu"
)

_TIME_MESSAGE = "⏰ Bạn có thể hỏi thời gian hiện tại bằng chức năng lấy thời gian của bot."

_DATE_MESSAGE = "📅 Hôm nay là một ngày tuyệt vời! Nếu bot hỗ trợ thời gian thực mình sẽ trả về ngày hiện tại."

_HOW_ARE_YOU_MESSAGE = "😊 Mình luôn sẵn sàng hỗ trợ bạn!"

_NAME_MESSAGE = "🤖 Mình là Discord AI Assistant."

_CREATOR_MESSAGE = "👨‍💻 Mình được phát triển để hỗ trợ người dùng trên Discord."

_PING_MESSAGE = "🏓 Pong!"

_VERSION_MESSAGE = "📦 Phiên bản hiện tại: v1.0.0"

_CONTACT_MESSAGE = "📨 Nếu cần hỗ trợ thêm, hãy liên hệ quản trị viên của máy chủ."

# Mỗi entry: tập các câu (đã chuẩn hoá — thường/không dấu câu) khớp CHÍNH XÁC
# thì trả lời tương ứng. Dùng match chính xác (không phải substring) để tránh
# nhận nhầm câu hỏi thật sự có chứa từ "hi"/"chào" ở đâu đó.
_FAQ_ENTRIES: list[tuple[set[str], str]] = [
    (
        {"hi", "hello", "hey", "yo", "alo", "chao", "chào", "xin chào", "xin chao", "chào bạn", "chao ban"},
        GREETING_MESSAGE,
    ),
    (
        {"cảm ơn", "cam on", "cảm ơn bạn", "cam on ban", "thanks", "thank you", "thank u", "tks", "thx"},
        _THANKS_MESSAGE,
    ),
    (
        {"bye", "goodbye", "tạm biệt", "tam biet", "hẹn gặp lại", "hen gap lai"},
        _BYE_MESSAGE,
    ),

    # 1. Giới thiệu bot
    (
        {
            "bạn là ai", "ban la ai", "who are you",
            "giới thiệu", "gioi thieu", "giới thiệu về bạn"
        },
        _INTRO_MESSAGE,
    ),

    # 2. Khả năng của bot
    (
        {
            "bạn làm được gì", "ban lam duoc gi",
            "chức năng", "chuc nang",
            "help", "trợ giúp", "tro giup"
        },
        _HELP_MESSAGE,
    ),

    # 3. Hỏi giờ
    (
        {
            "mấy giờ", "may gio",
            "bây giờ là mấy giờ", "bay gio la may gio",
            "time"
        },
        _TIME_MESSAGE,
    ),

    # 4. Hỏi ngày
    (
        {
            "hôm nay", "hom nay",
            "ngày bao nhiêu", "ngay bao nhieu",
            "today"
        },
        _DATE_MESSAGE,
    ),

    # 5. Hỏi sức khỏe
    (
        {
            "bạn khỏe không", "ban khoe khong",
            "khỏe không", "khoe khong",
            "how are you"
        },
        _HOW_ARE_YOU_MESSAGE,
    ),

    # 6. Hỏi tên
    (
        {
            "tên bạn là gì", "ten ban la gi",
            "bạn tên gì", "ban ten gi",
            "what is your name"
        },
        _NAME_MESSAGE,
    ),

    # 7. Hỏi tác giả
    (
        {
            "ai tạo ra bạn", "ai tao ra ban",
            "ai làm ra bạn", "developer",
            "creator", "author"
        },
        _CREATOR_MESSAGE,
    ),

    # 8. Ping
    (
        {
            "ping", "pong", "kiểm tra", "kiem tra",
            "test"
        },
        _PING_MESSAGE,
    ),

    # 9. Hỏi phiên bản
    (
        {
            "version", "phiên bản",
            "phien ban", "v1", "v2"
        },
        _VERSION_MESSAGE,
    ),

    # 10. Hỏi liên hệ quản trị
    (
        {
            "admin", "quản trị", "quan tri",
            "liên hệ", "lien he",
            "support", "hỗ trợ"
        },
        _CONTACT_MESSAGE,
    ),
]

def _normalize(text: str) -> str:
    normalized = text.strip().lower()
    normalized = re.sub(r"[!?.,~*_]+$", "", normalized)
    return re.sub(r"\s+", " ", normalized).strip()


def match_faq(question: str) -> str | None:
    """Trả về câu trả lời có sẵn nếu câu hỏi khớp FAQ, ngược lại trả None."""
    normalized = _normalize(question)
    for triggers, answer in _FAQ_ENTRIES:
        if normalized in triggers:
            return answer
    return None
