"""
📥 Message Indexer — Thành phần trung tâm của luồng nạp tin & truy xuất.

Nối 4 mảnh đã có sẵn thành một pipeline:
    tin nhắn → MessageStore (SQLite, mọi tin)
             → should_embed()? → EmbeddingManager → VectorStore (ChromaDB)

    câu hỏi  → EmbeddingManager → VectorStore.search() → top K tin liên quan

Nguồn nạp tin duy nhất là Discord Gateway (bot/client.py). Web API chỉ ĐỌC từ
cùng kho này (cùng MESSAGE_DB_PATH + MESSAGE_COLLECTION_NAME).

Cách dùng:
    indexer = MessageIndexer()
    await indexer.ingest(message_id="1", channel="thông-báo", author="Admin",
                         content="...", timestamp="2026-07-31T10:00:00")
    hits = await indexer.semantic_search("lịch workshop", top_k=5)
"""

import asyncio

from config.settings import (
    CHROMA_DB_PATH,
    MESSAGE_COLLECTION_NAME,
    MESSAGE_DB_PATH,
    TOP_K_RESULTS,
)
from rag.chunker import Chunk
from rag.embeddings import EmbeddingManager
from rag.message_filter import should_embed
from rag.vector_store import VectorStore
from storage.message_store import MessageStore
from utils.logger import setup_logger

logger = setup_logger(__name__)


class MessageIndexer:
    """Nạp tin nhắn vào SQLite + ChromaDB, và truy xuất lại theo ngữ nghĩa."""

    def __init__(
        self,
        store: MessageStore | None = None,
        vector_store: VectorStore | None = None,
        embedding_manager: EmbeddingManager | None = None,
    ):
        self.store = store or MessageStore(MESSAGE_DB_PATH)
        # Collection riêng cho tin nhắn — tách khỏi collection tài liệu mà
        # DocumentTool đang dùng, để 2 nguồn không lẫn vào nhau.
        self.vector_store = vector_store or VectorStore(
            persist_directory=CHROMA_DB_PATH,
            collection_name=MESSAGE_COLLECTION_NAME,
        )
        self.embedding_manager = embedding_manager or EmbeddingManager()

    async def ingest(
        self,
        message_id: str,
        channel: str,
        author: str,
        content: str,
        timestamp: str,
        reply_to: str = "",
        edited: bool = False,
    ) -> bool:
        """Lưu tin nhắn; embed nếu tin đủ 'đáng giá'. Trả True nếu đã embed."""
        is_new = self.store.add_message(
            message_id=message_id,
            channel=channel,
            author=author,
            timestamp=timestamp,
            content=content,
            reply_to=reply_to,
            edited=edited,
        )
        if not is_new:
            # Đã nạp trước đó (vd backfill chạy lại) — bỏ qua để khỏi embed 2 lần.
            return False

        if not should_embed(content, channel):
            logger.debug(f"Bỏ qua embed cho tin {message_id} (#{channel}).")
            return False

        # EmbeddingManager là API đồng bộ (blocking) — chạy trong thread riêng
        # để không chặn event loop của Discord bot / FastAPI.
        embedding = await asyncio.to_thread(self.embedding_manager.embed_text, content)
        if not embedding:
            logger.warning(f"Không tạo được embedding cho tin {message_id}.")
            return False

        chunk = Chunk(
            text=content,
            metadata={
                # ChromaDB không nhận None trong metadata — mọi giá trị phải là
                # str/int/float/bool.
                "channel": channel,
                "author": author,
                "timestamp": timestamp,
                "message_id": str(message_id),
                "reply_to": reply_to or "",
                "edited": bool(edited),
            },
        )
        await asyncio.to_thread(self.vector_store.add_documents, [chunk], [embedding])
        self.store.mark_embedded(message_id)
        logger.info(f"Đã embed tin {message_id} từ #{channel}.")
        return True

    async def semantic_search(self, query: str, top_k: int = TOP_K_RESULTS) -> list[dict]:
        """Tìm top K tin nhắn liên quan nhất theo ngữ nghĩa."""
        embedding = await asyncio.to_thread(self.embedding_manager.embed_query, query)
        if not embedding:
            logger.warning("Không tạo được embedding cho câu hỏi.")
            return []
        return await asyncio.to_thread(self.vector_store.search, embedding, top_k)

    def keyword_search(self, query: str, channel: str | None = None, limit: int = TOP_K_RESULTS) -> list[dict]:
        """Tìm theo từ khoá trên MỌI kênh — nguồn cho /tool_search."""
        return self.store.keyword_search(query, channel=channel, limit=limit)
