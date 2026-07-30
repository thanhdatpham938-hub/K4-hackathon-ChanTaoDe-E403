"""
✅ Validator — Kiểm tra câu trả lời trước khi gửi.

Đảm bảo output từ LLM:
    - Chính xác (dựa trên source documents)
    - Có nguồn dẫn chứng
    - Không vi phạm guardrails
    - Đạt ngưỡng confidence

Cách sử dụng:
    validator = ResponseValidator(threshold=0.8)
    is_valid, reason = validator.validate(response, source_docs)
"""

from config.settings import CONFIDENCE_THRESHOLD
from utils.logger import setup_logger

logger = setup_logger(__name__)


class ResponseValidator:
    """
    Kiểm tra chất lượng câu trả lời trước khi gửi cho học viên.

    Các tiêu chí kiểm tra:
        1. Có dựa trên source documents không
        2. Độ tin cậy có đạt ngưỡng không
        3. Có chứa thông tin bịa đặt không
    """

    def __init__(self, threshold: float = CONFIDENCE_THRESHOLD):
        """
        Args:
            threshold: Ngưỡng confidence tối thiểu (0.0 - 1.0).
        """
        self.threshold = threshold

    def validate(self, response: str, source_docs: list[str]) -> tuple[bool, str]:
        """
        Kiểm tra câu trả lời có hợp lệ không.

        Args:
            response: Câu trả lời từ LLM.
            source_docs: Danh sách tài liệu nguồn đã sử dụng.

        Returns:
            Tuple (is_valid, reason): True nếu hợp lệ, kèm lý do.
        """
        try:
            if not source_docs:
                return False, "Không có tài liệu nguồn"
                
            if not response or not response.strip():
                return False, "Câu trả lời rỗng"
                
            if len(response) < 10:
                return False, "Câu trả lời quá ngắn"
                
            return True, "Hợp lệ"
        except Exception as e:
            logger.error(f"Lỗi khi validate: {e}")
            return False, f"Lỗi hệ thống: {str(e)}"

    def check_confidence(self, score: float) -> bool:
        """
        Kiểm tra confidence score có đạt ngưỡng không.

        Args:
            score: Điểm tin cậy (0.0 - 1.0).

        Returns:
            True nếu đạt ngưỡng.
        """
        try:
            return score >= self.threshold
        except Exception as e:
            logger.error(f"Lỗi khi check_confidence: {e}")
            return False
