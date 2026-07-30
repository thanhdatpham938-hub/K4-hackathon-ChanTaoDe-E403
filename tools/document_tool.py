"""
📄 Document Tool — Tra cứu tài liệu hướng dẫn.

Tìm SOP/hướng dẫn phù hợp → trả về step-by-step.
Sử dụng cho các câu hỏi dạng "làm sao để...", "cách nộp bài..."

Cách sử dụng:
    doc_tool = DocumentTool(vector_store, embedding_manager)
    result = await doc_tool.execute("Làm sao để nộp bài tập?")
    # result.content = "Bước 1: Đăng nhập... Bước 2: ..."
"""

from tools.base import BaseTool, ToolResult
from utils.logger import setup_logger
from rag.vector_store import VectorStore
from rag.embeddings import EmbeddingManager
from config.settings import TOP_K_RESULTS

logger = setup_logger(__name__)


class DocumentTool(BaseTool):
    """
    Tool tra cứu tài liệu hướng dẫn thao tác.

    Flow:
        1. Nhận câu hỏi dạng hướng dẫn
        2. Tạo embedding cho câu hỏi
        3. Tìm tài liệu SOP/guide liên quan trong vector store
        4. Trả về nội dung đã format
    """

    name = "document"
    description = "Tra cứu tài liệu hướng dẫn thao tác (cách nộp bài, cách đăng ký, cách sử dụng...)"

    def __init__(self, vector_store: VectorStore, embedding_manager: EmbeddingManager = None):
        """
        Args:
            vector_store: VectorStore instance (ChromaDB wrapper).
            embedding_manager: EmbeddingManager instance (optional).
        """
        self.vector_store = vector_store
        self.embedding_manager = embedding_manager or EmbeddingManager()

    async def execute(self, query: str, context: dict | None = None) -> ToolResult:
        """
        Tìm tài liệu hướng dẫn liên quan.

        Args:
            query: Câu hỏi dạng hướng dẫn.
            context: Ngữ cảnh bổ sung.

        Returns:
            ToolResult: Nội dung hướng dẫn + nguồn tài liệu.
        """
        logger.info(f"Looking up document: {query[:50]}...")
        try:
            # Tạo embedding cho câu hỏi
            query_embedding = self.embedding_manager.embed_query(query)

            if not query_embedding:
                logger.warning("Embedding rỗng, không thể lookup document.")
                return ToolResult(content="", sources=[], confidence=0.0)

            # Query vector store (không dùng filter vì ChromaDB đang dùng cosine distance)
            raw_results = self.vector_store.search(query_embedding, n_results=TOP_K_RESULTS)

            if not raw_results:
                return ToolResult(content="", sources=[], confidence=0.0)

            # Tổng hợp kết quả
            content = "\n\n".join([r["text"] for r in raw_results])
            sources = list(set([r["metadata"].get("source", "") for r in raw_results if r.get("metadata")]))
            distances = [r["distance"] for r in raw_results if r.get("distance") is not None]
            avg_score = (sum(1 - d for d in distances) / len(distances)) if distances else 0.5

            return ToolResult(
                content=content,
                sources=sources,
                confidence=avg_score,
            )
        except Exception as e:
            logger.error(f"Lỗi khi lookup document: {e}")
            return ToolResult(content="", sources=[], confidence=0.0)
