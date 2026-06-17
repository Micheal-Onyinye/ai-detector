import pdfplumber
from pathlib import Path
from .base import BaseParser

class PdfParser(BaseParser):
    """Parser for PDF files."""

    def parse(self, file_path: Path) -> str:
        if not file_path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")
        
        try:
            text = []
            with pdfplumber.open(file_path) as pdf:
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text.append(page_text)
            
            return "\n".join(text)
        except Exception as e:
            raise ValueError(f"Failed to parse PDF file: {str(e)}")
