"""
⚙️ Settings — Quản lý cấu hình hệ thống.

Load biến môi trường từ file .env, định nghĩa các hằng số
cấu hình cho toàn bộ ứng dụng.

Cách sử dụng:
    from config.settings import DISCORD_TOKEN, GEMINI_API_KEY
"""

import os
from dotenv import load_dotenv

# Load biến môi trường từ file .env
load_dotenv()

# ==========================================
# Discord Configuration
# ==========================================
DISCORD_TOKEN: str = os.getenv("DISCORD_TOKEN", "")
BOT_PREFIX: str = "!"

# ==========================================
# Google Gemini Configuration
# ==========================================
GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")
GEMINI_MODEL: str = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

# ==========================================
# RAG Configuration
# ==========================================
CHROMA_DB_PATH: str = os.getenv("CHROMA_DB_PATH", "data/chroma_db")
CHUNK_SIZE: int = int(os.getenv("CHUNK_SIZE", "500"))
CHUNK_OVERLAP: int = int(os.getenv("CHUNK_OVERLAP", "50"))
TOP_K_RESULTS: int = int(os.getenv("TOP_K_RESULTS", "5"))

# Discord message search. Mỗi lần hỏi, bot chỉ đọc lịch sử các kênh mà nó có
# quyền xem; các giới hạn này giúp tránh quét quá nhiều và gặp rate limit.
DISCORD_SEARCH_MAX_CHANNELS: int = int(os.getenv("DISCORD_SEARCH_MAX_CHANNELS", "30"))
DISCORD_SEARCH_MESSAGES_PER_CHANNEL: int = int(os.getenv("DISCORD_SEARCH_MESSAGES_PER_CHANNEL", "100"))

# ==========================================
# Agent Configuration
# ==========================================
CONFIDENCE_THRESHOLD: float = float(os.getenv("CONFIDENCE_THRESHOLD", "0.8"))
MAX_RESPONSE_LENGTH: int = int(os.getenv("MAX_RESPONSE_LENGTH", "1900"))

# ==========================================
# Logging Configuration
# ==========================================
LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
LOG_FILE: str = os.getenv("LOG_FILE", "logs/kute.log")

# ==========================================
# Validation — Kiểm tra cấu hình bắt buộc
# ==========================================
REQUIRED_VARS = {
    "DISCORD_TOKEN": DISCORD_TOKEN,
    "GEMINI_API_KEY": GEMINI_API_KEY,
}


def validate_config() -> None:
    """Kiểm tra tất cả biến môi trường bắt buộc đã được cấu hình."""
    missing = [name for name, value in REQUIRED_VARS.items() if not value]
    if missing:
        raise EnvironmentError(
            f"Thiếu biến môi trường bắt buộc: {', '.join(missing)}. "
            f"Vui lòng kiểm tra file .env"
        )
