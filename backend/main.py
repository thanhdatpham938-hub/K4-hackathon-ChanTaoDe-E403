"""
🤖 Chatbot Agent Kute — Entry Point

Khởi tạo và chạy Discord Bot Agent.
File này là điểm bắt đầu duy nhất của ứng dụng.

Cách chạy:
    python main.py
"""

from google import genai

from config.settings import DISCORD_TOKEN, GEMINI_API_KEY, GEMINI_MODEL, CHROMA_DB_PATH, validate_config
from config.prompts import BOT_PERSONA
from bot.client import create_bot
from bot.handlers import set_agent_controller
from agent.controller import AgentController
from agent.router import QuestionRouter
from agent.validator import ResponseValidator
from guardrails.input_filter import InputFilter
from guardrails.output_filter import OutputFilter
from rag.loader import DocumentLoader
from rag.chunker import TextChunker
from rag.embeddings import EmbeddingManager
from rag.vector_store import VectorStore
from tools.search_tool import SearchTool
from tools.document_tool import DocumentTool
from utils.logger import setup_logger

logger = setup_logger(__name__)


def build_rag_pipeline() -> tuple[VectorStore, EmbeddingManager]:
    """
    Xây dựng RAG pipeline: load tài liệu → chunk → embed → lưu vào vector store.

    Returns:
        Tuple (VectorStore đã populate, EmbeddingManager dùng chung).
    """
    logger.info("📚 Đang xây dựng RAG pipeline...")

    embedding_manager = EmbeddingManager()
    # VectorStore dùng đúng tên param: persist_directory
    vector_store = VectorStore(persist_directory=CHROMA_DB_PATH)

    loader = DocumentLoader()
    chunker = TextChunker()

    # Load tài liệu từ ../data/vlearn-pack/transcript
    docs = loader.load_directory("../data/vlearn-pack/transcript")

    if not docs:
        logger.warning("⚠️  Không tìm thấy tài liệu trong ../data/vlearn-pack/transcript. Bot sẽ dùng fallback.")
        return vector_store, embedding_manager

    if vector_store.get_stats().get("count", 0) > 0:
        logger.info(f"✅ RAG pipeline sẵn sàng (sử dụng cache ChromaDB): {vector_store.get_stats()}")
        return vector_store, embedding_manager

    # Chia thành chunks
    chunks = chunker.chunk(docs)
    logger.info(f"✂️  Đã chia thành {len(chunks)} chunks")

    # Tạo embeddings cho từng chunk và lưu vào vector store
    texts = [c.text for c in chunks]  # Chunk dùng .text không phải .content
    embeddings = embedding_manager.embed_batch(texts)

    if embeddings:
        vector_store.add_documents(chunks, embeddings)
        stats = vector_store.get_stats()
        logger.info(f"✅ RAG pipeline sẵn sàng: {stats}")
    else:
        logger.warning("⚠️  Không tạo được embeddings. Kiểm tra GEMINI_API_KEY.")

    return vector_store, embedding_manager


def build_agent(bot, vector_store: VectorStore, embedding_manager: EmbeddingManager) -> AgentController:
    """
    Khởi tạo Agent Controller với tất cả components.

    Args:
        vector_store: VectorStore đã được populate.
        embedding_manager: EmbeddingManager dùng chung.

    Returns:
        AgentController sẵn sàng xử lý câu hỏi.
    """
    logger.info("🧠 Đang khởi tạo Agent Controller...")

    # Khởi tạo Gemini model qua adapter tương thích
    from config.gemini_model import GeminiModel
    model = GeminiModel(
        api_key=GEMINI_API_KEY,
        model_name=GEMINI_MODEL,
        system_instruction=BOT_PERSONA,
    )

    # Khởi tạo tools — dùng chung embedding_manager để tránh tạo lại nhiều lần
    tools = {
        "SEARCH": SearchTool(bot=bot),
        "DOCUMENT": DocumentTool(vector_store=vector_store, embedding_manager=embedding_manager),
    }

    # Khởi tạo router, validator, guardrails
    router = QuestionRouter(model=model)
    validator = ResponseValidator()
    input_filter = InputFilter()
    output_filter = OutputFilter()

    # AgentController lookup tools bằng tool_type.value.upper() → "SEARCH" / "DOCUMENT"
    agent = AgentController(
        router=router,
        tools=tools,
        input_filter=input_filter,
        output_filter=output_filter,
        model=model,
    )

    logger.info("✅ Agent Controller sẵn sàng!")
    return agent


def main():
    """Khởi tạo tất cả components và chạy bot."""
    logger.info("🚀 Đang khởi động Chatbot Agent Kute...")

    # Kiểm tra cấu hình
    validate_config()

    # 1. Khởi tạo bot trước để SearchTool có thể đọc lịch sử Discord.
    bot = create_bot()

    # 2. Xây dựng RAG pipeline (vẫn dùng cho DocumentTool)
    vector_store, embedding_manager = build_rag_pipeline()

    # 3. Khởi tạo Agent Controller
    agent = build_agent(bot, vector_store, embedding_manager)

    # 4. Inject agent vào bot handlers
    set_agent_controller(agent)

    # 5. Chạy Discord Bot
    logger.info("🤖 Discord Bot đang khởi động...")
    bot.run(DISCORD_TOKEN)


if __name__ == "__main__":
    main()
