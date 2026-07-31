"""
🧪 Test Tools — Kiểm tra các tools.

Đảm bảo SearchTool và DocumentTool trả về kết quả đúng format.
"""

import pytest

# from tools.search_tool import SearchTool
# from tools.document_tool import DocumentTool
# from tools.base import ToolResult


class TestSearchTool:
    """Test suite cho SearchTool."""

    def test_search_returns_tool_result(self):
        """Search tool trả về ToolResult."""
        # result = await search_tool.execute("Lịch khai giảng")
        # assert isinstance(result, ToolResult)
        pass

    def test_search_returns_sources(self):
        """Kết quả search phải kèm nguồn dẫn chứng."""
        # result = await search_tool.execute("Học phí khóa Python")
        # assert len(result.sources) > 0
        pass

    def test_search_no_results(self):
        """Khi không tìm thấy → trả về empty result."""
        # result = await search_tool.execute("câu hỏi không liên quan xyz123")
        # assert result.content == ""
        # assert result.confidence == 0.0
        pass


class TestDocumentTool:
    """Test suite cho DocumentTool."""

    def test_document_returns_tool_result(self):
        """Document tool trả về ToolResult."""
        pass

    def test_document_returns_guide_content(self):
        """Kết quả phải chứa nội dung hướng dẫn."""
        pass
