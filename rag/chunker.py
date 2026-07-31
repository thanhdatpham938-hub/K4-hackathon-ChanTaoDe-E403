"""
Text chunker module.
"""
from dataclasses import dataclass
from utils.logger import setup_logger
from rag.loader import Document

logger = setup_logger(__name__)

@dataclass
class Chunk:
    text: str
    metadata: dict

class TextChunker:
    """Text chunker with recursive splitting."""
    def __init__(self, chunk_size: int = 1000, chunk_overlap: int = 200):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.separators = ["\n\n", "\n", ".", " ", ""]

    def chunk(self, documents: list[Document]) -> list[Chunk]:
        """Chunk a list of documents."""
        chunks = []
        for doc in documents:
            try:
                split_texts = self._split_text(doc.content, self.separators)
                for text in split_texts:
                    chunks.append(Chunk(text=text.strip(), metadata=doc.metadata))
            except Exception as e:
                logger.error(f"Error chunking document {doc.metadata.get('source', 'unknown')}: {e}")
        return chunks

    def _split_text(self, text: str, separators: list[str]) -> list[str]:
        """Recursively split text based on separators."""
        if len(text) <= self.chunk_size:
            return [text]

        separator = separators[-1]
        for s in separators:
            if s == "":
                separator = s
                break
            if s in text:
                separator = s
                break

        if separator != "":
            splits = text.split(separator)
        else:
            splits = list(text)

        good_splits = []
        current_split = ""

        for s in splits:
            if len(current_split) + len(s) + len(separator) > self.chunk_size and current_split:
                good_splits.append(current_split)
                current_split = s
            else:
                if current_split:
                    current_split += separator + s
                else:
                    current_split = s
                    
        if current_split:
            good_splits.append(current_split)

        final_splits = []
        for s in good_splits:
            if len(s) > self.chunk_size and len(separators) > 1:
                next_separators = separators[separators.index(separator) + 1:] if separator in separators else separators
                final_splits.extend(self._split_text(s, next_separators))
            else:
                final_splits.append(s)

        return final_splits
