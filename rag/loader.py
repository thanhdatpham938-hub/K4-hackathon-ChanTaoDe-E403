"""
Document loader module.
"""
from dataclasses import dataclass, field
from pathlib import Path
from utils.logger import setup_logger

try:
    import pypdf
except ImportError:
    pypdf = None

try:
    import docx
except ImportError:
    docx = None

logger = setup_logger(__name__)

@dataclass
class Document:
    content: str
    metadata: dict = field(default_factory=dict)

class DocumentLoader:
    """Document loader."""
    SUPPORTED_EXTENSIONS = {'.pdf', '.md', '.docx', '.txt'}

    def load_directory(self, dir_path: str) -> list[Document]:
        """Load all supported documents from a directory."""
        dir_path = Path(dir_path)
        documents = []
        if not dir_path.is_dir():
            logger.error(f"Directory not found: {dir_path}")
            return documents
        
        for file_path in dir_path.rglob('*'):
            if file_path.is_file() and file_path.suffix.lower() in self.SUPPORTED_EXTENSIONS:
                try:
                    documents.extend(self._load_file(file_path))
                except Exception as e:
                    logger.error(f"Error loading {file_path}: {e}")
        return documents

    def _load_file(self, file_path: Path) -> list[Document]:
        """Load a single file."""
        ext = file_path.suffix.lower()
        if ext == '.pdf':
            return self._load_pdf(file_path)
        elif ext == '.md':
            return self._load_markdown(file_path)
        elif ext == '.docx':
            return self._load_docx(file_path)
        elif ext == '.txt':
            return self._load_text(file_path)
        else:
            logger.warning(f"Unsupported extension: {ext}")
            return []

    def _load_pdf(self, path: Path) -> list[Document]:
        """Load a PDF file."""
        if pypdf is None:
            logger.error("pypdf is not installed.")
            return []
        documents = []
        try:
            with open(path, 'rb') as f:
                reader = pypdf.PdfReader(f)
                for i, page in enumerate(reader.pages):
                    text = page.extract_text()
                    if text:
                        documents.append(Document(
                            content=text,
                            metadata={"source": str(path), "page": i + 1}
                        ))
        except Exception as e:
            logger.error(f"Failed to load PDF {path}: {e}")
        return documents

    def _load_markdown(self, path: Path) -> list[Document]:
        """Load a markdown file."""
        try:
            content = path.read_text(encoding='utf-8')
            return [Document(content=content, metadata={"source": str(path)})]
        except Exception as e:
            logger.error(f"Failed to load Markdown {path}: {e}")
            return []

    def _load_docx(self, path: Path) -> list[Document]:
        """Load a DOCX file."""
        if docx is None:
            logger.error("python-docx is not installed.")
            return []
        try:
            doc_obj = docx.Document(path)
            content = "\n".join([para.text for para in doc_obj.paragraphs])
            return [Document(content=content, metadata={"source": str(path)})]
        except Exception as e:
            logger.error(f"Failed to load DOCX {path}: {e}")
            return []

    def _load_text(self, path: Path) -> list[Document]:
        """Load a text file."""
        try:
            content = path.read_text(encoding='utf-8')
            return [Document(content=content, metadata={"source": str(path)})]
        except Exception as e:
            logger.error(f"Failed to load TXT {path}: {e}")
            return []
