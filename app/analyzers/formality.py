from typing import Dict, Any
from .base import BaseAnalyzer

class FormalityAnalyzer(BaseAnalyzer):
    """Measures academic tone and lack of contractions."""

    CONTRACTIONS = ["can't", "don't", "won't", "it's", "i'm", "you're", "they're", "we're"]
    FORMAL_WORDS = ["therefore", "thus", "consequently", "subsequently", "heretofore"]

    @property
    def name(self) -> str:
        return "Formality"

    def analyze(self, data: Dict[str, Any]) -> float:
        text = data.get("raw_text", "").lower()
        tokens = data.get("tokens", [])
        if not tokens:
            return 50.0

        contraction_count = sum(text.count(c) for c in self.CONTRACTIONS)
        formal_count = sum(text.count(f) for f in self.FORMAL_WORDS)
        
        # High formality (low contractions, high formal words) -> AI-like
        
        if contraction_count == 0 and formal_count > 2:
            return 90.0
        elif contraction_count < 2:
            return 70.0
        elif contraction_count > 5:
            return 20.0
        else:
            return 50.0
