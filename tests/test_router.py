"""
🧪 Test Router — Kiểm tra phân loại câu hỏi.

Đảm bảo Router phân loại đúng loại câu hỏi
vào đúng tool (SEARCH / DOCUMENT / UNKNOWN).
"""

import pytest

# from agent.router import QuestionRouter, ToolType


class TestQuestionRouter:
    """Test suite cho QuestionRouter."""

    # TODO: Uncomment khi implement xong QuestionRouter

    # @pytest.fixture
    # def router(self):
    #     """Tạo router instance cho test."""
    #     # Mock model
    #     return QuestionRouter(model=None)

    def test_classify_search_question(self):
        """Câu hỏi về thông tin → SEARCH."""
        # Ví dụ: "Lịch khai giảng tháng 8?" → SEARCH
        # result = await router.classify("Lịch khai giảng tháng 8?")
        # assert result == ToolType.SEARCH
        pass

    def test_classify_document_question(self):
        """Câu hỏi về hướng dẫn → DOCUMENT."""
        # Ví dụ: "Làm sao để nộp bài tập?" → DOCUMENT
        # result = await router.classify("Làm sao để nộp bài tập?")
        # assert result == ToolType.DOCUMENT
        pass

    def test_classify_unknown_question(self):
        """Câu hỏi ngoài phạm vi → UNKNOWN."""
        # Ví dụ: "Thời tiết hôm nay thế nào?" → UNKNOWN
        # result = await router.classify("Thời tiết hôm nay thế nào?")
        # assert result == ToolType.UNKNOWN
        pass
