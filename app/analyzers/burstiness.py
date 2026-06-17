import statistics
from typing import Dict, Any
from .base import BaseAnalyzer

class BurstinessAnalyzer(BaseAnalyzer):
    """Measures variation in sentence lengths."""

    @property
    def name(self) -> str:
        return "Burstiness"

    def analyze(self, data: Dict[str, Any]) -> float:
        sentences = data.get("sentences", [])
        if len(sentences) < 2:
            return 50.0  # Neutral score for insufficient data

        sentence_lengths = [len(s.split()) for s in sentences]
        
        # Calculate standard deviation
        try:
            variance = statistics.stdev(sentence_lengths)
        except statistics.StatisticsError:
            return 50.0

        # Normalization based on blueprint:
        # > 15   -> 10
        # 10-15  -> 30
        # 5-10   -> 70
        # < 5    -> 95
        
        if variance > 15:
            return 10.0
        elif variance > 10:
            # Linear interpolation between 10 and 30
            # (15 - variance) / (15 - 10) * (30 - 10) + 10
            return 10 + (15 - variance) / 5 * 20
        elif variance > 5:
            # Linear interpolation between 30 and 70
            return 30 + (10 - variance) / 5 * 40
        else:
            # Linear interpolation between 70 and 95
            return 70 + (5 - variance) / 5 * 25
