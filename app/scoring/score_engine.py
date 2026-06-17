from typing import Dict, List, Any
import statistics
from ..analyzers.base import BaseAnalyzer

class ScoringEngine:
    """Aggregates scores from multiple analyzers and calculates final metrics."""

    BASIC_WEIGHTS = {
        "Burstiness": 0.25,
        "Vocabulary Richness": 0.20,
        "Structure": 0.15,
        "Repetition": 0.15,
        "Readability": 0.10,
        "AI Phrases": 0.10,
        "Formality": 0.05
    }

    ADVANCED_WEIGHTS = {
        "Perplexity": 0.40,
        "Burstiness": 0.15,
        "Vocabulary Richness": 0.10,
        "Structure": 0.10,
        "Repetition": 0.10,
        "Readability": 0.05,
        "AI Phrases": 0.05,
        "Formality": 0.05
    }

    def __init__(self, mode: str = "basic"):
        self.mode = mode
        self.weights = self.ADVANCED_WEIGHTS if mode == "advanced" else self.BASIC_WEIGHTS

    def calculate_final_score(self, signal_scores: Dict[str, float]) -> Dict[str, Any]:
        """
        Calculates the final weighted score, confidence, and risk category.
        
        Args:
            signal_scores: Dictionary mapping analyzer names to their 0-100 scores.
            
        Returns:
            Dictionary with final_score, confidence, risk_category, and details.
        """
        if not signal_scores:
            return {
                "final_score": 0,
                "confidence_score": 0,
                "confidence_label": "Low",
                "risk_category": "Unknown",
                "signals": {}
            }

        weighted_sum = 0.0
        total_weight = 0.0
        
        for name, score in signal_scores.items():
            weight = self.weights.get(name, 0.0)
            weighted_sum += score * weight
            total_weight += weight
        
        # Normalize in case some analyzers were missing
        final_score = weighted_sum / total_weight if total_weight > 0 else 0
        
        # Confidence calculation (based on blueprint: 100 - stdev)
        scores_list = list(signal_scores.values())
        if len(scores_list) > 1:
            stdev = statistics.stdev(scores_list)
            confidence_score = max(0, min(100, 100 - stdev))
        else:
            confidence_score = 50.0

        return {
            "final_score": round(final_score, 2),
            "confidence_score": round(confidence_score, 2),
            "confidence_label": self._get_confidence_label(confidence_score),
            "risk_category": self._get_risk_category(final_score),
            "signals": signal_scores
        }

    def _get_confidence_label(self, score: float) -> str:
        if score > 70:
            return "High"
        elif score > 40:
            return "Medium"
        else:
            return "Low"

    def _get_risk_category(self, score: float) -> str:
        if score <= 30:
            return "Likely Human"
        elif score <= 60:
            return "Mixed Indicators"
        elif score <= 80:
            return "Likely AI-Assisted"
        else:
            return "Strong AI Indicators"

    def get_top_contributors(self, signal_scores: Dict[str, float], limit: int = 3) -> List[str]:
        """Identifies the top signals contributing to the AI score."""
        # Sort by score descending (highest AI indicators first)
        sorted_signals = sorted(signal_scores.items(), key=lambda x: x[1], reverse=True)
        
        contributors = []
        for name, score in sorted_signals[:limit]:
            if score > 60:
                contributors.append(f"+ High {name} indicator")
            elif score < 30:
                contributors.append(f"- Low {name} indicator (Human-like)")
        
        return contributors
