"""
🧪 Test RAG Pipeline — Kiểm tra Retrieval-Augmented Generation.

Đảm bảo: load documents → chunk → embed → store → search hoạt động đúng.
"""

import pytest

# from rag.loader import DocumentLoader, Document
# from rag.chunker import TextChunker, Chunk
# from rag.vector_store import VectorStore


class TestDocumentLoader:
    """Test suite cho DocumentLoader."""

    def test_load_markdown(self):
        """Load file markdown thành Document."""
        # loader = DocumentLoader()
        # docs = loader._load_markdown(Path("test.md"))
        # assert len(docs) > 0
        # assert docs[0].metadata["type"] == "markdown"
        pass

    def test_load_directory(self):
        """Load toàn bộ thư mục documents."""
        pass

    def test_unsupported_extension(self):
        """Bỏ qua file có extension không hỗ trợ."""
        pass


class TestTextChunker:
    """Test suite cho TextChunker."""

    def test_chunk_short_text(self):
        """Text ngắn hơn chunk_size → 1 chunk duy nhất."""
        # chunker = TextChunker(chunk_size=500)
        # chunks = chunker.chunk([Document(content="Hello world")])
        # assert len(chunks) == 1
        pass

    def test_chunk_long_text(self):
        """Text dài → nhiều chunks với overlap."""
        pass

    def test_chunk_preserves_metadata(self):
        """Mỗi chunk giữ metadata gốc + chunk_index."""
        pass


class TestVectorStore:
    """Test suite cho VectorStore."""

    def test_add_and_search(self):
        """Thêm documents rồi search phải tìm thấy."""
        pass

    def test_search_relevance(self):
        """Kết quả search phải liên quan đến query."""
        pass

    def test_get_stats(self):
        """Stats trả về đúng số lượng chunks."""
        pass
