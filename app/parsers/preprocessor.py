import spacy
import re
from typing import List, Dict

class TextPreprocessor:
    """Utility for cleaning and tokenizing text using spaCy."""

    def __init__(self, model: str = "en_core_web_sm"):
        try:
            self.nlp = spacy.load(model)
        except OSError:
            # If model is not found, we'll need to download it
            # This is a fallback, ideally it's downloaded during setup
            import os
            os.system(f"python -m spacy download {model}")
            self.nlp = spacy.load(model)

    def preprocess(self, text: str) -> Dict:
        """
        Preprocesses text into sentences, tokens, and cleaned versions.
        """
        # Clean text for spaCy processing (remove excessive whitespace but keep single spaces)
        cleaned_text = re.sub(r'\s+', ' ', text).strip()
        
        doc = self.nlp(cleaned_text)
        
        sentences = [sent.text.strip() for sent in doc.sents if len(sent.text.strip()) > 0]
        
        tokens = [token.text for token in doc if not token.is_punct and not token.is_space]
        
        return {
            "raw_text": text,
            "cleaned_text": cleaned_text,
            "sentences": sentences,
            "tokens": tokens,
            "doc": doc # Keep the spaCy doc for advanced analysis
        }

    def get_paragraphs(self, raw_text: str) -> List[str]:
        """Splits raw text into paragraphs based on double newlines."""
        paragraphs = [p.strip() for p in re.split(r'\n\s*\n', raw_text) if len(p.strip()) > 0]
        return paragraphs
