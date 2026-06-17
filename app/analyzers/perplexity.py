from typing import Dict, Any, Optional
from .base import BaseAnalyzer
from ..models.ollama_client import OllamaClient

class PerplexityAnalyzer(BaseAnalyzer):
    """Measures text predictability using a local LLM via Ollama."""

    def __init__(self, client: Optional[OllamaClient] = None):
        self.client = client or OllamaClient()

    @property
    def name(self) -> str:
        return "Perplexity"

    def analyze(self, data: Dict[str, Any]) -> float:
        text = data.get("raw_text", "")
        if not text:
            return 50.0

        try:
            return self.client.get_perplexity(text)
        except Exception:
            # Fallback if Ollama is not running
            return 50.0
