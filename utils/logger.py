"""
📋 Logger — Structured logging cho production.

Cấu hình logging với 2 output:
    - Console: Log ra terminal (có màu)
    - File: Ghi ra file logs/kute.log (rotation)

Cách sử dụng:
    from utils.logger import setup_logger
    logger = setup_logger(__name__)
    logger.info("Bot đã khởi động")
    logger.error("Lỗi API", exc_info=True)
"""

import logging
import os
from logging.handlers import RotatingFileHandler

from config.settings import LOG_LEVEL, LOG_FILE

# Format chuẩn cho log
LOG_FORMAT = "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"
DATE_FORMAT = "%Y-%m-%d %H:%M:%S"

# File rotation: max 10MB, giữ 5 file backup
MAX_BYTES = 10 * 1024 * 1024  # 10 MB
BACKUP_COUNT = 5


def setup_logger(name: str) -> logging.Logger:
    """
    Tạo và cấu hình logger cho một module.

    Args:
        name: Tên module (thường dùng __name__).

    Returns:
        Logger instance đã cấu hình.
    """
    logger = logging.getLogger(name)

    # Tránh thêm handler trùng lặp
    if logger.handlers:
        return logger

    logger.setLevel(getattr(logging, LOG_LEVEL.upper(), logging.INFO))

    # --- Console Handler ---
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(logging.Formatter(LOG_FORMAT, DATE_FORMAT))
    logger.addHandler(console_handler)

    # --- File Handler (với rotation) ---
    try:
        log_dir = os.path.dirname(LOG_FILE)
        if log_dir:
            os.makedirs(log_dir, exist_ok=True)

        file_handler = RotatingFileHandler(
            LOG_FILE,
            maxBytes=MAX_BYTES,
            backupCount=BACKUP_COUNT,
            encoding="utf-8",
        )
        file_handler.setFormatter(logging.Formatter(LOG_FORMAT, DATE_FORMAT))
        logger.addHandler(file_handler)
    except Exception as e:
        logger.warning(f"Không thể tạo file log: {e}")

    return logger
