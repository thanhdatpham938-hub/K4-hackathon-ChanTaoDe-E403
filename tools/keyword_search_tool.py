"""
🔎 Keyword Search Tool — Nguồn cho lệnh /tool_search.

Khác với MessageSearchTool (chỉ thấy tin đã embed = kênh chính thức),
tool này tìm từ khoá trên TOÀN BỘ tin nhắn trong SQLite — kể cả kênh không
chính thức. Đây là lý do người dùng phải gọi tường minh /tool_search khi muốn
tra thông tin ngoài các kênh chính thức.

Cách dùng:
    tool = KeywordSearchTool(indexer)
    result = await tool.execute("deadline nộp bài")
"""

from config.settings import TOP_K_RESULTS
from tools.base import BaseTool, ToolResult
from utils.helpers import format_message_header, format_timestamp
from utils.logger import setup_logger

logger = setup_logger(__name__)


class KeywordSearchTool(BaseTool):
    """Tìm từ khoá trên mọi kênh đã lưu (bao gồm kênh không chính thức)."""

    name = "tool_search"
    description = "Tìm từ khoá trong tin nhắn của MỌI kênh, kể cả kênh không chính thức"

    def __init__(self, indexer, limit: int = TOP_K_RESULTS):
        self.indexer = indexer
        self.limit = limit

    async def execute(self, query: str, context: dict | None = None) -> ToolResult:
        rows = self.indexer.keyword_search(query, limit=self.limit)
        if not rows:
            logger.info(f"/tool_search không tìm thấy tin nào cho: {query[:50]}")
            return ToolResult(content="", sources=[], confidence=0.0)

        content = "\n\n".join(self._format_row(row) for row in rows)
        sources = []
        for row in rows:
            label = " · ".join(
                part
                for part in (
                    f"#{row.get('channel', '')}" if row.get("channel") else "",
                    row.get("author", ""),
                    format_timestamp(row.get("timestamp", "")),
                )
                if part
            )
            if label and label not in sources:
                sources.append(label)

        logger.info(f"/tool_search: tìm thấy {len(rows)} tin.")
        return ToolResult(content=content, sources=sources, confidence=1.0)

    @staticmethod
    def _format_row(row: dict) -> str:
        header = format_message_header(
            row.get("channel", ""),
            row.get("author", ""),
            row.get("timestamp", ""),
        )
        return f"{header}\n{row.get('content', '')}".strip()
