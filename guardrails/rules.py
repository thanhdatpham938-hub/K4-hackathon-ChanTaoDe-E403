"""
📜 Rules — Định nghĩa các quy tắc an toàn.

Hard rules không thể bị override bởi prompt injection
hoặc bất kỳ input nào từ user.

Cách sử dụng:
    from guardrails.rules import BLOCKED_TOPICS, PERSONAL_DATA_PATTERNS
"""

import re

# ==========================================
# Các chủ đề bị cấm trả lời
# ==========================================
BLOCKED_TOPICS = [
    "chính trị",
    "tôn giáo",
    "cá cược",
    "cờ bạc",
    "bạo lực",
    "vũ khí",
    "ma túy",
    "khiêu dâm",
    "hack",
    "crack",
]

# ==========================================
# Regex patterns phát hiện thông tin cá nhân
# ==========================================
PERSONAL_DATA_PATTERNS = [
    re.compile(r"\b\d{9,12}\b"),  # Số điện thoại / CMND
    re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b"),  # Email
    re.compile(r"\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b"),  # IP address
    re.compile(r"\b\d{4}[\s-]?\d{4}[\s-]?\d{4}[\s-]?\d{4}\b"),  # Số thẻ tín dụng
]

# ==========================================
# Phạm vi cho phép (whitelist topics)
# ==========================================
ALLOWED_SCOPE = [
    "khóa học",
    "lịch học",
    "học phí",
    "bài tập",
    "giảng viên",
    "tài liệu",
    "hướng dẫn",
    "đăng ký",
    "chứng chỉ",
    "nộp bài",
    "thông báo",
    "khai giảng",
    "lớp học",
    "chương trình",
]

# ==========================================
# Giới hạn & ngưỡng
# ==========================================
MAX_QUESTION_LENGTH = 500  # Số ký tự tối đa cho câu hỏi
MIN_QUESTION_LENGTH = 2  # Số ký tự tối thiểu
