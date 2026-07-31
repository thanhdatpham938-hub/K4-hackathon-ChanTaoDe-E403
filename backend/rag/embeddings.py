"""
Embeddings module — dùng google-genai SDK mới.
"""
from google import genai
from utils.logger import setup_logger
from config.settings import GEMINI_API_KEY

logger = setup_logger(__name__)

# Khởi tạo client một lần duy nhất (module-level)
_client = genai.Client(api_key=GEMINI_API_KEY)
_EMBEDDING_MODEL = "gemini-embedding-001"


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
            return result.embeddings[0].values[:768]
        except Exception as e:
            logger.error(f"Error embedding query: {e}")
            return [0.0] * 768

    def get_embedding(self, query: str) -> list[float]:
        """Alias cho embed_query — tạo embedding cho câu hỏi."""
        return self.embed_query(query)

    def embed_batch(self, texts: list[str]) -> list[list[float]]:
        """Embed a batch of texts (for indexing many documents)."""
        if not texts:
            return []
        embeddings = []
        batch_size = 90
        try:
            for i in range(0, len(texts), batch_size):
                batch = texts[i:i + batch_size]
                result = _client.models.embed_content(
                    model=self.model,
                    contents=batch,
                )
                embeddings.extend([e.values for e in result.embeddings])
            return embeddings
        except Exception as e:
            logger.error(f"Error embedding batch: {e}")
            logger.info("Using fallback dummy embeddings due to error.")
            return [[0.0] * 768 for _ in texts]
