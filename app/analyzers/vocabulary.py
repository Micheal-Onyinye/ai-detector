from typing import Dict, Any
from .base import BaseAnalyzer

class VocabularyAnalyzer(BaseAnalyzer):
    """Measures lexical diversity (Type-Token Ratio)."""

    @property
    def name(self) -> str:
        return "Vocabulary Richness"

    def analyze(self, data: Dict[str, Any]) -> float:
        tokens = [t.lower() for t in data.get("tokens", [])]
        if not tokens:
            return 50.0

        total_words = len(tokens)
        unique_words = len(set(tokens))
        
        ttr = unique_words / total_words

        # Normalization based on blueprint:
        # > 0.70    -> 15
        # 0.55-0.70 -> 40
        # 0.40-0.55 -> 70
        # < 0.40    -> 90
        
        if ttr > 0.70:
            return 15.0
        elif ttr > 0.55:
            # Linear interpolation between 15 and 40
            return 15 + (0.70 - ttr) / 0.15 * 25
        elif ttr > 0.40:
            # Linear interpolation between 40 and 70
            return 40 + (0.55 - ttr) / 0.15 * 30
        else:
            # Linear interpolation between 70 and 90
            # Clamp ttr to avoid excessive scores for extremely low ttr if needed, 
            # but here we just interpolate down to 0.0
            return 70 + (0.40 - ttr) / 0.40 * 20
