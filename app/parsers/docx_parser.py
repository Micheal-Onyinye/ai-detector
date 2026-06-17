from docx import Document
from pathlib import Path
from .base import BaseParser

class DocxParser(BaseParser):
    """Parser for Microsoft Word (.docx) files."""

    def parse(self, file_path: Path) -> str:
        if not file_path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")
        
        try:
            doc = Document(file_path)
            full_text = []
            for para in doc.paragraphs:
                full_text.append(para.text)
            return "\n".join(full_text)
        except Exception as e:
            raise ValueError(f"Failed to parse DOCX file: {str(e)}")
