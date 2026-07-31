"""
🔀 Router — Phân loại câu hỏi.

Sử dụng LLM (Gemini) để xác định intent của câu hỏi
→ quyết định tool nào sẽ xử lý.

Các loại phân loại:
    - SEARCH: Hỏi thông tin (lịch, học phí, thông báo...)
    - DOCUMENT: Hỏi hướng dẫn thao tác (cách nộp bài, cách đăng ký...)
    - UNKNOWN: Không liên quan đến khóa học

Cách sử dụng:
    router = QuestionRouter(model)
    tool_type = await router.classify("Lịch khai giảng khi nào?")
    # → "SEARCH"
"""

from enum import Enum

from config.prompts import ROUTER_PROMPT_TEMPLATE
from utils.logger import setup_logger

logger = setup_logger(__name__)


class ToolType(str, Enum):
    """Các loại tool mà Router có thể chọn."""

    SEARCH = "SEARCH"  # Tìm kiếm thông tin
    DOCUMENT = "DOCUMENT"  # Tra cứu tài liệu hướng dẫn
    UNKNOWN = "UNKNOWN"  # Không xác định / ngoài phạm vi
    NONE = "NONE"  # Không cần dùng tool


class QuestionRouter:
    """
    Phân loại câu hỏi → chọn tool phù hợp.

    Sử dụng few-shot prompting với Gemini để phân loại
    câu hỏi vào các category: SEARCH, DOCUMENT, UNKNOWN.
    """

    def __init__(self, model):
        """
        Args:
            model: Gemini GenerativeModel instance.
        """
        self.model = model

    async def classify(self, question: str) -> ToolType:
        """
        Phân loại câu hỏi vào loại tool phù hợp.

        Args:
            question: Câu hỏi từ học viên.

        Returns:
            ToolType: Loại tool nên xử lý câu hỏi này.
        """
        logger.info(f"Classifying: {question[:50]}...")
        try:
            prompt = ROUTER_PROMPT_TEMPLATE.format(question=question)
            response = await self.model.generate_content_async(prompt)
            result = response.text.strip().upper()

            try:
                return ToolType(result)
            except ValueError:
                logger.warning(f"Router không nhận diện được: {result}")
                return ToolType.UNKNOWN
        except Exception as e:
            logger.error(f"Lỗi khi classify: {e}")
            return ToolType.UNKNOWN
