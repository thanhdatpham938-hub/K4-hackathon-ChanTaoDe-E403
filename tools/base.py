"""
🔧 Base Tool — Interface chung cho tất cả tools.

Mọi tool đều phải kế thừa BaseTool và implement method execute().
Đảm bảo tính nhất quán giữa các tools.

Cách tạo tool mới:
    class MyNewTool(BaseTool):
        name = "my_tool"
        description = "Mô tả tool"

        async def execute(self, query, context=None):
            # Logic xử lý
            return ToolResult(content="...", sources=["..."])
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field


@dataclass
class ToolResult:
    """Kết quả trả về từ một tool."""

    content: str  # Nội dung tìm được
    sources: list[str] = field(default_factory=list)  # Nguồn tài liệu
    confidence: float = 0.0  # Độ tin cậy kết quả
    metadata: dict = field(default_factory=dict)  # Thông tin bổ sung


class BaseTool(ABC):
    """
    Abstract base class cho tất cả tools.

    Mọi tool phải có:
        - name: Tên định danh (dùng trong routing)
        - description: Mô tả chức năng (dùng cho LLM chọn tool)
        - execute(): Method xử lý chính
    """

    name: str = ""
    description: str = ""

    @abstractmethod
    async def execute(self, query: str, context: dict | None = None) -> ToolResult:
        """
        Thực thi tool với câu hỏi đầu vào.

        Args:
            query: Câu hỏi / yêu cầu cần xử lý.
            context: Ngữ cảnh bổ sung (lịch sử hội thoại, metadata...).

        Returns:
            ToolResult: Kết quả xử lý.
        """
        ...

    def __repr__(self) -> str:
        return f"<Tool: {self.name}>"
