from abc import ABC, abstractmethod
from pathlib import Path

class BaseParser(ABC):
    """Abstract base class for all file parsers."""

    @abstractmethod
    def parse(self, file_path: Path) -> str:
        """
        Extract text from the given file path.
        
        Args:
            file_path: Path to the file to be parsed.
            
        Returns:
            Extracted text as a string.
            
        Raises:
            FileNotFoundError: If the file does not exist.
            ValueError: If the file format is not supported or parsing fails.
        """
        pass
