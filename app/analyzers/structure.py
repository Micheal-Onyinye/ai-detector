import statistics
from typing import Dict, Any
from .base import BaseAnalyzer

class StructureAnalyzer(BaseAnalyzer):
    """Measures paragraph uniformity."""

    @property
    def name(self) -> str:
        return "Structure"

    def analyze(self, data: Dict[str, Any]) -> float:
        # We need raw text to extract paragraphs properly
        raw_text = data.get("raw_text", "")
        if not raw_text:
            return 50.0

        # Split by double newlines or similar
        import re
        paragraphs = [p.strip() for p in re.split(r'\n\s*\n', raw_text) if len(p.strip()) > 0]
        
        if len(paragraphs) < 2:
            return 50.0

        paragraph_lengths = [len(p.split()) for p in paragraphs]
        
        try:
            variance = statistics.stdev(paragraph_lengths)
        except statistics.StatisticsError:
            return 50.0

        # High variance -> Human-like (Low AI Score)
        # Low variance  -> AI-like (High AI Score)
        
        if variance > 50:
            return 10.0
        elif variance > 20:
            return 40.0
        elif variance > 10:
            return 70.0
        else:
            return 90.0
