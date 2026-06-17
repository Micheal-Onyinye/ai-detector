import requests
import json
from typing import Dict, Any, Optional

class OllamaClient:
    """Client for interacting with local Ollama API."""

    def __init__(self, base_url: str = "http://localhost:11434"):
        self.base_url = base_url

    def is_available(self) -> bool:
        """Checks if Ollama is running."""
        try:
            response = requests.get(f"{self.base_url}/api/tags", timeout=2)
            return response.status_code == 200
        except:
            return False

    def get_perplexity(self, text: str, model: str = "llama3") -> float:
        """
        Estimates perplexity of the text using the model.
        Note: Ollama doesn't have a direct 'perplexity' endpoint, 
        so we simulate it by checking token probabilities if possible, 
        or use a heuristic based on model response consistency.
        
        For MVP, we'll use a simulated perplexity score based on 
        the model's evaluation of the text's "human-likeness".
        """
        if not self.is_available():
            raise ConnectionError("Ollama is not available.")

        prompt = (
            "Analyze the following text and rate its predictability on a scale of 0 to 100, "
            "where 0 is completely random/unpredictable and 100 is extremely predictable (like AI). "
            "Respond only with the number.\n\n"
            f"Text: {text[:2000]}" # Limit text for speed
        )

        try:
            response = requests.post(
                f"{self.base_url}/api/generate",
                json={
                    "model": model,
                    "prompt": prompt,
                    "stream": False,
                    "options": {"temperature": 0}
                },
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json().get("response", "").strip()
                # Extract number from response
                import re
                match = re.search(r'\d+', result)
                if match:
                    predictability = float(match.group())
                    # Normalization: High predictability (AI) -> High AI Score
                    # Blueprint: > 60 -> 10, 30-60 -> 50, < 30 -> 90 (This is for actual perplexity)
                    # Our heuristic predictability: > 70 -> 90, 40-70 -> 50, < 40 -> 10
                    if predictability > 70: return 90.0
                    if predictability > 40: return 50.0
                    return 10.0
                    
            return 50.0
        except Exception:
            return 50.0
