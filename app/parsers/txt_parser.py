from pathlib import Path
from .base import BaseParser

class TxtParser(BaseParser):
    """Parser for plain text files."""

    def parse(self, file_path: Path) -> str:
        if not file_path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")
        
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                return f.read()
        except UnicodeDecodeError:
            # Fallback for other common encodings if UTF-8 fails
            with open(file_path, "r", encoding="latin-1") as f:
                return f.read()
        except Exception as e:
            raise ValueError(f"Failed to parse TXT file: {str(e)}")
