from abc import ABC, abstractmethod
from typing import Dict, Any

class BaseAnalyzer(ABC):
    """Abstract base class for all linguistic analyzers."""

    @abstractmethod
    def analyze(self, data: Dict[str, Any]) -> float:
        """
        Analyze the preprocessed data and return an AI-likeness score (0-100).
        
        Args:
            data: Preprocessed data containing sentences, tokens, etc.
            
        Returns:
            AI-likeness score from 0 (Human) to 100 (AI).
        """
        pass

    @property
    @abstractmethod
    def name(self) -> str:
        """The name of the analyzer."""
        pass
