"""
Embeddings module — dùng google-genai SDK mới.
"""
from google import genai
from utils.logger import setup_logger
from config.settings import EMBEDDING_MODEL, GEMINI_API_KEY

logger = setup_logger(__name__)

# Khởi tạo client một lần duy nhất (module-level)
_client = genai.Client(api_key=GEMINI_API_KEY)
_EMBEDDING_MODEL = EMBEDDING_MODEL


class EmbeddingManager:
    """Manages text embeddings using Google Generative AI."""

    def __init__(self):
        self.model = _EMBEDDING_MODEL

    def embed_text(self, text: str) -> list[float]:
        """Embed a single document text (for indexing)."""
        try:
            result = _client.models.embed_content(
                model=self.model,
                contents=text,
            )
            return result.embeddings[0].values
        except Exception as e:
            logger.error(f"Error embedding text: {e}")
            return []

    def embed_query(self, query: str) -> list[float]:
        """Embed a search query (for retrieval)."""
        try:
            result = _client.models.embed_content(
                model=self.model,
                contents=query,
            )
            return result.embeddings[0].values
        except Exception as e:
            logger.error(f"Error embedding query: {e}")
            return []

    def get_embedding(self, query: str) -> list[float]:
        """Alias cho embed_query — tạo embedding cho câu hỏi."""
        return self.embed_query(query)

    def embed_batch(self, texts: list[str]) -> list[list[float]]:
        """Embed a batch of texts (for indexing many documents)."""
        if not texts:
            return []
        try:
            result = _client.models.embed_content(
                model=self.model,
                contents=texts,
            )
            return [e.values for e in result.embeddings]
        except Exception as e:
            logger.error(f"Error embedding batch: {e}")
            return []
