"""
🔍 Message Search Tool — Semantic search trên kho tin nhắn Discord.

Thay cho cách cũ (nhồi toàn bộ nội dung kênh vào context LLM): chỉ lấy top 3-5
tin liên quan nhất theo ngữ nghĩa, nên prompt gọn và LLM không phải tự lọc
giữa đống nhiễu.

Chỉ tìm trong các tin đã được embed — tức tin ở kênh chính thức hoặc có tag
(xem rag/message_filter.py). Muốn tìm ở kênh không chính thức thì dùng
/tool_search (tools/keyword_search_tool.py).

Cách dùng:
    tool = MessageSearchTool(indexer)
    result = await tool.execute("Lịch workshop khi nào?")
"""

from config.settings import TOP_K_RESULTS
from tools.base import BaseTool, ToolResult
from utils.logger import setup_logger

logger = setup_logger(__name__)


class MessageSearchTool(BaseTool):
    """Tìm tin nhắn liên quan bằng vector similarity."""

    name = "message_search"
    description = "Tìm thông tin trong các thông báo/tài liệu chính thức đã lưu từ Discord"

    def __init__(self, indexer, top_k: int = TOP_K_RESULTS):
        self.indexer = indexer
        self.top_k = top_k

    async def execute(self, query: str, context: dict | None = None) -> ToolResult:
        hits = await self.indexer.semantic_search(query, top_k=self.top_k)
        if not hits:
            logger.info("Semantic search không tìm được tin nhắn nào.")
            return ToolResult(content="", sources=[], confidence=0.0)

        content = "\n\n".join(self._format_hit(hit) for hit in hits)
        sources = []
        for hit in hits:
            metadata = hit.get("metadata") or {}
            channel = metadata.get("channel", "")
            author = metadata.get("author", "")
            label = f"#{channel} — {author}".strip(" —")
            if label and label not in sources:
                sources.append(label)

        distances = [hit["distance"] for hit in hits if hit.get("distance") is not None]
        confidence = (sum(1 - d for d in distances) / len(distances)) if distances else 0.5
        # Kẹp về [0, 1] — cosine distance có thể > 1 khiến confidence âm, mà
        # confidence 0.0 lại là tín hiệu "không tìm thấy" của AgentController.
        confidence = min(1.0, max(0.01, confidence))

        logger.info(f"Semantic search: {len(hits)} tin | confidence={confidence:.2f}")
        return ToolResult(content=content, sources=sources, confidence=confidence)

    @staticmethod
    def _format_hit(hit: dict) -> str:
        metadata = hit.get("metadata") or {}
        channel = metadata.get("channel", "")
        author = metadata.get("author", "")
        timestamp = metadata.get("timestamp", "")
        header = f"[#{channel} | {author} | {timestamp}]"
        return f"{header}\n{hit.get('text', '')}".strip()
