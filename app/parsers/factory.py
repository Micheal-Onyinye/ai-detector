from pathlib import Path
from typing import Dict, Type
from .base import BaseParser
from .txt_parser import TxtParser
from .md_parser import MdParser
from .pdf_parser import PdfParser
from .docx_parser import DocxParser

class ParserFactory:
    """Factory for creating the appropriate parser based on file extension."""

    _parsers: Dict[str, Type[BaseParser]] = {
        ".txt": TxtParser,
        ".md": MdParser,
        ".pdf": PdfParser,
        ".docx": DocxParser
    }

    @classmethod
    def get_parser(cls, file_path: Path) -> BaseParser:
        """
        Returns a parser instance suitable for the file extension.
        
        Args:
            file_path: Path to the file.
            
        Returns:
            An instance of a BaseParser subclass.
            
        Raises:
            ValueError: If the file extension is not supported.
        """
        extension = file_path.suffix.lower()
        parser_class = cls._parsers.get(extension)
        
        if not parser_class:
            supported = ", ".join(cls._parsers.keys())
            raise ValueError(f"Unsupported file format: {extension}. Supported formats: {supported}")
        
        return parser_class()
