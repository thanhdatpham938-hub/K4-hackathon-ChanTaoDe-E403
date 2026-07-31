"""
🔨 Helpers — Các hàm tiện ích dùng chung.

Tập hợp các utility functions được dùng bởi nhiều module.

Cách sử dụng:
    from utils.helpers import truncate_text, format_sources
"""

from datetime import datetime, timedelta, timezone

# Việt Nam là UTC+7 và không có DST, nên offset cố định là chính xác —
# không cần zoneinfo/tzdata (vốn hay thiếu trên Windows).
_VN_TIMEZONE = timezone(timedelta(hours=7))


def format_timestamp(raw: str) -> str:
    """
    Đổi timestamp ISO của Discord sang dạng người Việt đọc được.

    Discord trả timestamp UTC kèm micro giây, rất khó đọc khi trích nguồn:
        "2026-07-31T03:02:55.365000+00:00"  →  "10:02 31/07/2026"

    Args:
        raw: Chuỗi timestamp dạng ISO.

    Returns:
        Chuỗi "HH:MM DD/MM/YYYY" theo giờ Việt Nam, hoặc trả nguyên đầu vào
        nếu không parse được (không nuốt dữ liệu của người dùng).
    """
    if not raw:
        return ""
    try:
        parsed = datetime.fromisoformat(raw)
    except ValueError:
        return raw

    # Chỉ đổi múi giờ khi biết chắc múi giờ gốc; timestamp naive thì giữ nguyên
    # thay vì đoán bừa rồi hiển thị sai giờ.
    if parsed.tzinfo is not None:
        parsed = parsed.astimezone(_VN_TIMEZONE)
    return parsed.strftime("%H:%M %d/%m/%Y")


def format_message_header(channel: str, author: str, timestamp: str) -> str:
    """
    Dòng tiêu đề của một tin nhắn khi trích dẫn làm nguồn.

    Dùng chung cho MessageSearchTool và KeywordSearchTool để nguồn hiển thị
    nhất quán — đây cũng là định dạng mà LLM chép lại vào phần "Nguồn:".

    Ví dụ:
        >>> format_message_header("thong-bao-chinh-thuc", "Nguyễn Hải Yến",
        ...                       "2026-07-31T03:02:55.365000+00:00")
        '[#thong-bao-chinh-thuc · Nguyễn Hải Yến · 10:02 31/07/2026]'
    """
    parts = [f"#{channel}" if channel else "", author, format_timestamp(timestamp)]
    return "[" + " · ".join(part for part in parts if part) + "]"


def truncate_text(text: str, max_length: int = 100, suffix: str = "...") -> str:
    """
    Cắt ngắn text nếu vượt quá max_length.

    Args:
        text: Văn bản cần cắt.
        max_length: Độ dài tối đa.
        suffix: Hậu tố thêm vào khi cắt.

    Returns:
        Text đã cắt ngắn (nếu cần).
    """
    if len(text) <= max_length:
        return text
    return text[: max_length - len(suffix)] + suffix


def format_sources(sources: list[str]) -> str:
    """
    Format danh sách nguồn tài liệu thành chuỗi hiển thị.

    Args:
        sources: Danh sách tên file / URL nguồn.

    Returns:
        Chuỗi đã format.

    Ví dụ:
        >>> format_sources(["guide.pdf", "faq.md"])
        "📎 Nguồn: guide.pdf, faq.md"
    """
    if not sources:
        return ""
    unique_sources = list(dict.fromkeys(sources))  # Loại bỏ trùng, giữ thứ tự
    return f"📎 Nguồn: {', '.join(unique_sources)}"


def sanitize_input(text: str) -> str:
    """
    Làm sạch input từ user.
    Loại bỏ ký tự đặc biệt nguy hiểm, trim whitespace.

    Args:
        text: Input cần làm sạch.

    Returns:
        Text đã làm sạch.
    """
    # Loại bỏ whitespace thừa
    text = " ".join(text.split())
    # Strip
    text = text.strip()
    return text


def split_into_pages(text: str, page_size: int = 1900) -> list[str]:
    """
    Chia text dài thành các trang nhỏ (dùng cho Discord 2000 char limit).

    Args:
        text: Văn bản dài.
        page_size: Kích thước mỗi trang.

    Returns:
        Danh sách các trang.
    """
    if len(text) <= page_size:
        return [text]

    pages = []
    while text:
        if len(text) <= page_size:
            pages.append(text)
            break

        # Ưu tiên cắt tại dấu xuống dòng
        split_at = text.rfind("\n", 0, page_size)
        if split_at == -1:
            split_at = page_size

        pages.append(text[:split_at])
        text = text[split_at:].lstrip()

    return pages
