import pytest
from app.analyzers.burstiness import BurstinessAnalyzer
from app.analyzers.vocabulary import VocabularyAnalyzer
from app.analyzers.repetition import RepetitionAnalyzer

def test_burstiness_analyzer():
    analyzer = BurstinessAnalyzer()
    
    # High variance (Human-like)
    data = {
        "sentences": [
            "Short sentence.",
            "This is a much longer sentence that should increase the variance of the sentence lengths significantly.",
            "Another short one.",
            "And here is one more sentence of medium length to provide a good spread for the standard deviation calculation."
        ]
    }
    score = analyzer.analyze(data)
    assert score < 50  # Should be human-like

    # Low variance (AI-like)
    data = {
        "sentences": [
            "This is a sentence.",
            "That is a sentence.",
            "This is a sentence.",
            "That is a sentence."
        ]
    }
    score = analyzer.analyze(data)
    assert score > 70  # Should be AI-like

def test_vocabulary_analyzer():
    analyzer = VocabularyAnalyzer()
    
    # High diversity
    data = {
        "tokens": ["the", "quick", "brown", "fox", "jumps", "over", "lazy", "dog"]
    }
    score = analyzer.analyze(data)
    assert score < 30

    # Low diversity
    data = {
        "tokens": ["the", "the", "the", "the", "the", "the", "the", "the"]
    }
    score = analyzer.analyze(data)
    assert score > 70

def test_repetition_analyzer():
    analyzer = RepetitionAnalyzer()
    
    # High repetition
    data = {
        "tokens": ["this", "is", "a", "test", "this", "is", "a", "test", "this", "is", "a", "test"]
    }
    score = analyzer.analyze(data)
    assert score > 50

    # Low repetition
    data = {
        "tokens": ["the", "quick", "brown", "fox", "jumped", "over", "a", "very", "lazy", "sleeping", "dog"]
    }
    score = analyzer.analyze(data)
    assert score < 30
