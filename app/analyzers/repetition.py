from typing import Dict, Any, List
from collections import Counter
from .base import BaseAnalyzer

class RepetitionAnalyzer(BaseAnalyzer):
    """Measures repeated language patterns (bigrams/trigrams)."""

    @property
    def name(self) -> str:
        return "Repetition"

    def analyze(self, data: Dict[str, Any]) -> float:
        tokens = [t.lower() for t in data.get("tokens", [])]
        if len(tokens) < 10:
            return 50.0

        bigrams = [" ".join(tokens[i:i+2]) for i in range(len(tokens)-1)]
        trigrams = [" ".join(tokens[i:i+3]) for i in range(len(tokens)-2)]
        
        bigram_counts = Counter(bigrams)
        trigram_counts = Counter(trigrams)
        
        repeated_bigrams = sum(count for count in bigram_counts.values() if count > 1)
        repeated_trigrams = sum(count for count in trigram_counts.values() if count > 1)
        
        repetition_ratio = (repeated_bigrams + repeated_trigrams) / (len(bigrams) + len(trigrams))

        # Normalization based on blueprint:
        # Low    -> 10
        # Medium -> 50
        # High   -> 90
        
        if repetition_ratio < 0.05:
            return 10.0
        elif repetition_ratio < 0.15:
            return 50.0
        else:
            return 90.0
        
        # More refined linear interpolation could be added here later.
