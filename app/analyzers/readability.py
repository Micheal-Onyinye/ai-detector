import textstat
from typing import Dict, Any
from .base import BaseAnalyzer

class ReadabilityAnalyzer(BaseAnalyzer):
    """Measures text readability using Flesch-Kincaid."""

    @property
    def name(self) -> str:
        return "Readability"

    def analyze(self, data: Dict[str, Any]) -> float:
        text = data.get("raw_text", "")
        if not text:
            return 50.0

        # Flesch Reading Ease: 0-100 (Higher is easier)
        # AI writing often has a "balanced" readability (60-70 range)
        # Human writing is more variable.
        # Blueprint says weight remains low.
        
        fre = textstat.flesch_reading_ease(text)
        
        # Scoring logic for readability is less explicit in blueprint.
        # Let's assume high readability (very simple) or very low (very complex) 
        # is more human-like than the "perfect" AI average.
        
        if 60 <= fre <= 80:
            return 80.0 # Typical AI range
        elif 40 <= fre < 60 or 80 < fre <= 90:
            return 40.0
        else:
            return 20.0
