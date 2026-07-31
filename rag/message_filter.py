"""
🧹 Message Filter — Quyết định tin nhắn nào đáng đưa vào vector store.

Không phải tin nào cũng đáng embed: "hi", "ok", "thanks" chỉ làm nhiễu kết quả
tìm kiếm và tốn quota embedding. Chỉ giữ lại tin thực sự mang thông tin:
    - đủ dài (>= MIN_EMBED_LENGTH), VÀ
    - có tag [Thông báo]/[Update], HOẶC thuộc kênh chính thức.

Tin bị loại vẫn được lưu đầy đủ trong SQLite — người dùng tìm được qua
/tool_search, chỉ là không nằm trong luồng semantic search mặc định.

Cách dùng:
    from rag.message_filter import should_embed
    should_embed("Lịch workshop dời sang 19:30 thứ Sáu tuần này", "thông-báo-chính-thức")
"""

from agent.faq import match_faq
from config.settings import EMBED_TAGS, MIN_EMBED_LENGTH, OFFICIAL_CHANNELS
from utils.logger import setup_logger

logger = setup_logger(__name__)


def should_embed(content: str, channel: str) -> bool:
    """True nếu tin nhắn đáng được embed vào vector store."""
    text = (content or "").strip()
    if not text:
        return False

    # Tin xã giao — tái dùng đúng danh sách của FAQ thay vì viết lại
    # ("hi", "hello", "cảm ơn", "thanks"...).
    if match_faq(text) is not None:
        return False

    # Tag được kiểm TRƯỚC ngưỡng độ dài: người viết đã chủ động đánh dấu đây là
    # thông báo, nên nhận cả khi tin ngắn (vd "[Thông báo] Nghỉ lễ 2 ngày").
    lowered = text.lower()
    if any(tag in lowered for tag in EMBED_TAGS):
        return True

    # Ngưỡng độ dài chỉ để lọc chatter vụn ở các kênh chính thức.
    if len(text) < MIN_EMBED_LENGTH:
        return False

    return (channel or "").lstrip("#").lower() in OFFICIAL_CHANNELS
