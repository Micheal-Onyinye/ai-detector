from typing import Dict, Any
from .base import BaseAnalyzer

class AiPhrasesAnalyzer(BaseAnalyzer):
    """Detects common AI transition phrases."""

    AI_PHRASES = [
        "furthermore",
        "additionally",
        "moreover",
        "in conclusion",
        "it is important to note",
        "overall",
        "as we have seen",
        "in today's world",
        "this essay will",
        "to summarize",
        "lastly",
        "firstly",
        "secondly"
    ]

    @property
    def name(self) -> str:
        return "AI Phrases"

    def analyze(self, data: Dict[str, Any]) -> float:
        text = data.get("raw_text", "").lower()
        tokens = data.get("tokens", [])
        if not tokens:
            return 50.0

        count = 0
        for phrase in self.AI_PHRASES:
            # Simple substring count for phrases
            count += text.count(phrase)
        
        # Occurrences per 100 words
        ratio = (count / len(tokens)) * 100
        
        if ratio > 2.0:
            return 90.0
        elif ratio > 1.0:
            return 70.0
        elif ratio > 0.5:
            return 40.0
        else:
            return 10.0
