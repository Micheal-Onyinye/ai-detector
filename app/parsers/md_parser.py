import markdown
from pathlib import Path
from bs4 import BeautifulSoup
from .base import BaseParser

class MdParser(BaseParser):
    """Parser for Markdown files."""

    def parse(self, file_path: Path) -> str:
        if not file_path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")
        
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                md_content = f.read()
            
            # Convert Markdown to HTML
            html = markdown.markdown(md_content)
            
            # Use BeautifulSoup to extract text from HTML
            soup = BeautifulSoup(html, "html.parser")
            return soup.get_text()
        except Exception as e:
            raise ValueError(f"Failed to parse Markdown file: {str(e)}")
