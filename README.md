# AI Writing Analyzer

A privacy-first, offline-capable AI writing detection tool.

## Features

- **Multi-format Support**: Analyze TXT, Markdown, PDF, and DOCX files.
- **Explainable Scoring**: Get a detailed breakdown of indicators like burstiness, vocabulary richness, and structural consistency.
- **Privacy-First**: All analysis happens locally on your machine.
- **Advanced Mode**: Integration with local Ollama LLMs for perplexity analysis.
- **CLI & API**: Use it as a command-line tool or as a web service.

## Installation

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Setup assets (download spaCy model and NLTK data):
   ```bash
   python setup_assets.py
   ```

## Usage

### CLI

Analyze a file:
```bash
python -m app.cli.main essay.pdf
```

Analyze with advanced mode (requires Ollama):
```bash
python -m app.cli.main essay.pdf --advanced
```

Output as JSON:
```bash
python -m app.cli.main essay.pdf --json
```

### API

Start the server:
```bash
python -m uvicorn app.api.main:app --host 0.0.0.0 --port 8000
```

Analyze text:
```bash
curl -X POST "http://localhost:8000/api/v1/analyze-text" -H "Content-Type: application/json" -d '{"text": "Sample text here", "advanced": false}'
```

## Running Tests

```bash
python -m pytest
```
