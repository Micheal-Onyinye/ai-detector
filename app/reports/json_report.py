import json
from typing import Dict, Any

class JsonReport:
    """Generates a structured JSON report."""

    def generate(self, results: Dict[str, Any]) -> str:
        return json.dumps(results, indent=2)
