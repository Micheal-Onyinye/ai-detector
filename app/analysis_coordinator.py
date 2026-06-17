from pathlib import Path
from typing import Dict, Any, List, Optional
import sys

from .parsers.factory import ParserFactory
from .parsers.preprocessor import TextPreprocessor
from .analyzers.burstiness import BurstinessAnalyzer
from .analyzers.vocabulary import VocabularyAnalyzer
from .analyzers.readability import ReadabilityAnalyzer
from .analyzers.repetition import RepetitionAnalyzer
from .analyzers.structure import StructureAnalyzer
from .analyzers.ai_phrases import AiPhrasesAnalyzer
from .analyzers.formality import FormalityAnalyzer
from .analyzers.perplexity import PerplexityAnalyzer
from .scoring.score_engine import ScoringEngine

class AnalysisCoordinator:
    """Coordinates the entire analysis pipeline."""

    def __init__(self, mode: str = "basic"):
        self.mode = mode
        self.preprocessor = TextPreprocessor()
        self.scoring_engine = ScoringEngine(mode=mode)
        
        # Initialize analyzers
        self.analyzers = [
            BurstinessAnalyzer(),
            VocabularyAnalyzer(),
            ReadabilityAnalyzer(),
            RepetitionAnalyzer(),
            StructureAnalyzer(),
            AiPhrasesAnalyzer(),
            FormalityAnalyzer()
        ]
        
        if mode == "advanced":
            self.analyzers.append(PerplexityAnalyzer())

    def analyze_file(self, file_path: Path) -> Dict[str, Any]:
        """Runs the full analysis on a file."""
        parser = ParserFactory.get_parser(file_path)
        text = parser.parse(file_path)
        return self.analyze_text(text)

    def analyze_text(self, text: str) -> Dict[str, Any]:
        """Runs the full analysis on raw text."""
        data = self.preprocessor.preprocess(text)
        
        signal_scores = {}
        for analyzer in self.analyzers:
            signal_scores[analyzer.name] = analyzer.analyze(data)
        
        results = self.scoring_engine.calculate_final_score(signal_scores)
        contributors = self.scoring_engine.get_top_contributors(signal_scores)
        
        return {
            "results": results,
            "contributors": contributors
        }
