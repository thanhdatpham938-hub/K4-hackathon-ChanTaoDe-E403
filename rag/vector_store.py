"""
Vector store module.
"""
import uuid
import chromadb
from utils.logger import setup_logger
from rag.chunker import Chunk

logger = setup_logger(__name__)

class VectorStore:
    """Vector store using ChromaDB."""
    def __init__(self, persist_directory: str = "./chroma_db", collection_name: str = "kute_collection"):
        try:
            self.client = chromadb.PersistentClient(path=persist_directory)
            self.collection = self.client.get_or_create_collection(name=collection_name)
        except Exception as e:
            logger.error(f"Failed to initialize ChromaDB: {e}")

    def add_documents(self, chunks: list[Chunk], embeddings: list[list[float]]):
        """Add documents and their embeddings to the vector store."""
        if not chunks or not embeddings:
            logger.warning("Empty chunks or embeddings provided.")
            return
        
        if len(chunks) != len(embeddings):
            logger.error("Mismatch between number of chunks and embeddings.")
            return

        ids = [str(uuid.uuid4()) for _ in chunks]
        texts = [chunk.text for chunk in chunks]
        metadatas = [chunk.metadata for chunk in chunks]

        try:
            self.collection.add(
                ids=ids,
                embeddings=embeddings,
                documents=texts,
                metadatas=metadatas
            )
            logger.info(f"Added {len(chunks)} documents to vector store.")
        except Exception as e:
            logger.error(f"Error adding documents to vector store: {e}")

    def search(self, query_embedding: list[float], n_results: int = 5) -> list[dict]:
        """Search the vector store."""
        try:
            results = self.collection.query(
                query_embeddings=[query_embedding],
                n_results=n_results
            )
            
            search_results = []
            if results and results.get("documents"):
                for i in range(len(results["documents"][0])):
                    search_results.append({
                        "id": results["ids"][0][i],
                        "text": results["documents"][0][i],
                        "metadata": results["metadatas"][0][i],
                        "distance": results["distances"][0][i] if "distances" in results else None
                    })
            return search_results
        except Exception as e:
            logger.error(f"Error searching vector store: {e}")
            return []

    def delete_collection(self):
        """Delete the current collection."""
        try:
            collection_name = self.collection.name
            self.client.delete_collection(name=collection_name)
            logger.info(f"Deleted collection: {collection_name}")
            self.collection = self.client.get_or_create_collection(name=collection_name)
        except Exception as e:
            logger.error(f"Error deleting collection: {e}")

    def get_stats(self) -> dict:
        """Get collection statistics."""
        try:
            return {
                "count": self.collection.count(),
                "name": self.collection.name
            }
        except Exception as e:
            logger.error(f"Error getting stats: {e}")
            return {}
