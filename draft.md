# AI Writing Analyzer

## Complete MVP Blueprint

---

# 1. Project Overview

## Project Name

AI Writing Analyzer

## Purpose

AI Writing Analyzer is a privacy-first, offline-capable command-line tool that helps students, educators, researchers, and writers analyze written content and estimate the likelihood of AI assistance.

Unlike traditional AI detectors that provide only a percentage score, the platform provides:

* AI likelihood estimation
* Writing quality analysis
* Explainable scoring
* Readability analysis
* Vocabulary analysis
* Detailed signal breakdown
* Optional local AI analysis using Ollama

The system is designed to work entirely on a user's machine.

---

# 2. Primary Users

## Students

Use the tool before submission to:

* Check AI likelihood
* Improve writing quality
* Identify repetitive patterns
* Review readability

---

## Educators

Use the tool to:

* Review student submissions
* Identify AI-like writing patterns
* Analyze writing consistency
* Generate evidence-based reports

---

## Researchers & Writers

Use the tool to:

* Evaluate content quality
* Analyze writing style
* Improve readability
* Review vocabulary diversity

---

# 3. Core Features

## File Support

Supported formats:

* TXT (.txt)
* Markdown (.md)
* PDF (.pdf)
* Microsoft Word (.docx)

---

## Detection Modes

### Basic Mode

No Ollama required.

Uses:

* Burstiness Analysis
* Vocabulary Analysis
* Readability Analysis
* Repetition Analysis
* Structural Analysis
* Formality Analysis
* AI Phrase Fingerprints

---

### Advanced Mode

Requires:

* Ollama
* Local LLM Model

Additional analysis:

* Perplexity Scoring
* Predictability Analysis
* Human-Likeness Scoring

---

## Output Modes

### Standard Terminal Output

Human-friendly report.

### JSON Output

Developer-friendly structured output.

### Stdin Support

Accept text directly from terminal pipes.

---

## Explainable Results

Instead of:

AI Score: 82%

The system should provide:

AI Score: 82%

Contributing Factors:

* Predictable sentence structure
* Low burstiness
* High structural consistency
* Low perplexity

---

# 4. User Workflow

## Standard File Analysis

User command:

```bash
ai-analyze essay.docx
```

Workflow:

```text
User
 ↓
File Input
 ↓
Text Extraction
 ↓
Analysis Engine
 ↓
Scoring Engine
 ↓
Report Generator
 ↓
Terminal Output
```

---

## Advanced Analysis

User command:

```bash
ai-analyze essay.docx --advanced
```

Workflow:

```text
User
 ↓
File Input
 ↓
Text Extraction
 ↓
Heuristic Analysis
 ↓
Ollama Analysis
 ↓
Scoring Engine
 ↓
Report Generator
 ↓
Terminal Output
```

---

## JSON Output

User command:

```bash
ai-analyze essay.docx --json
```

Output:

```json
{
  "score": 74,
  "confidence": "high",
  "risk": "high",
  "mode": "advanced"
}
```

---

## Stdin Input

User command:

```bash
cat essay.txt | ai-analyze
```

or

```bash
echo "sample text" | ai-analyze
```

---

# 5. Technology Stack

## Core Backend

Python 3.12+

FastAPI

Uvicorn

Pydantic

---

## NLP Processing

spaCy

NLTK

textstat

scikit-learn

numpy

pandas

---

## File Parsing

pdfplumber

python-docx

markdown

---

## CLI

Typer

Rich

Colorama

---

## Local AI Layer

Ollama

Recommended Models:

* llama3
* mistral
* gemma

---

## Testing

pytest

pytest-cov

httpx

---

# 6. Project Structure

```text
ai-writing-analyzer/

├── app/
│
├── api/
│   ├── routes/
│   ├── schemas/
│   └── dependencies/
│
├── analyzers/
│   ├── burstiness.py
│   ├── vocabulary.py
│   ├── readability.py
│   ├── repetition.py
│   ├── structure.py
│   ├── formality.py
│   ├── ai_phrases.py
│   └── perplexity.py
│
├── parsers/
│   ├── txt_parser.py
│   ├── md_parser.py
│   ├── pdf_parser.py
│   └── docx_parser.py
│
├── scoring/
│   ├── score_engine.py
│   └── weights.py
│
├── reports/
│   ├── terminal_report.py
│   └── json_report.py
│
├── models/
│   └── ollama_client.py
│
├── cli/
│   └── main.py
│
├── tests/
│
├── sample_documents/
│
├── requirements.txt
│
└── README.md
```

---

# 7. Analysis Signals

## Burstiness Analysis

Purpose:

Measure sentence length variation.

Human writing:

More variation.

AI writing:

More consistency.

Weight:

15%

---

## Vocabulary Richness

Metrics:

* Type-token ratio
* Unique words
* Lexical diversity

Weight:

10%

---

## Readability Analysis

Metrics:

* Flesch Reading Ease
* Flesch-Kincaid Grade

Weight:

10%

---

## Repetition Analysis

Detect:

* Repeated phrases
* Repeated transitions
* Repeated structures

Weight:

10%

---

## Structural Analysis

Detect:

* Uniform paragraphs
* Uniform sentence patterns
* Predictable organization

Weight:

10%

---

## AI Phrase Fingerprints

Examples:

* Furthermore
* In conclusion
* Additionally
* It is important to note

Weight:

5%

---

## Formality Analysis

Detect:

* Academic tone
* Excessive formality
* Lack of contractions

Weight:

5%

---

## Perplexity Analysis

Advanced Mode Only

Measures:

* Predictability
* Token probability
* Human-likeness

Weight:

35%

---

# 8. Scoring Engine

Weighted scoring model:

```python
final_score = (
    burstiness * 0.15 +
    vocabulary * 0.10 +
    readability * 0.10 +
    repetition * 0.10 +
    structure * 0.10 +
    ai_phrases * 0.05 +
    formality * 0.05 +
    perplexity * 0.35
)
```

Normalize result:

0–100

---

# 9. Risk Categories

0–30

Likely Human

31–60

Mixed Indicators

61–80

Likely AI-Assisted

81–100

Strong AI Indicators

---

# 10. Confidence Levels

0–40

Low Confidence

41–70

Medium Confidence

71–100

High Confidence

---

# 11. CLI Commands

Basic analysis

```bash
ai-analyze essay.pdf
```

Advanced analysis

```bash
ai-analyze essay.pdf --advanced
```

JSON output

```bash
ai-analyze essay.pdf --json
```

Analyze text from stdin

```bash
cat essay.txt | ai-analyze
```

Batch analysis

```bash
ai-analyze submissions/*
```

---

# 12. FastAPI Endpoints

Analyze uploaded file

```http
POST /api/v1/analyze
```

Analyze raw text

```http
POST /api/v1/analyze-text
```

Health check

```http
GET /api/v1/health
```

FastAPI should use the exact same analysis engine as the CLI.

No duplicate logic should exist.

---

# 13. Testing Plan

## Unit Tests

Test:

* File parsers
* NLP analyzers
* Score calculations
* Report generation

Coverage target:

90%+

---

## Integration Tests

Verify:

TXT → Analysis → Score

PDF → Analysis → Score

DOCX → Analysis → Score

MD → Analysis → Score

---

## API Tests

Verify:

* File upload
* Raw text analysis
* Error handling
* JSON response validation

---

## Performance Tests

Target:

1,000-word document

Basic Mode:

Less than 3 seconds

Advanced Mode:

Less than 10 seconds

---

# 14. MVP Development Order

Phase 1

* File parsers
* TXT
* PDF
* DOCX
* MD

---

Phase 2

* Text preprocessing
* Tokenization
* Sentence splitting

---

Phase 3

* Burstiness analyzer
* Vocabulary analyzer
* Readability analyzer
* Repetition analyzer
* Structure analyzer
* Formality analyzer

---

Phase 4

* Scoring engine
* Confidence levels
* Risk levels

---

Phase 5

* Rich CLI interface
* Color output
* Progress indicators
* JSON output

---

Phase 6

* FastAPI integration
* Upload endpoints
* Validation

---

Phase 7

* Ollama integration
* Perplexity scoring
* Advanced mode

---

Phase 8

* End-to-end testing
* Performance optimization
* Documentation

---

# Final Goal

Build a privacy-first AI Writing Analyzer that:

* Runs locally
* Works offline
* Supports students and educators
* Provides explainable AI likelihood scores
* Offers writing-quality insights
* Supports CLI and FastAPI
* Uses Ollama optionally for advanced analysis
* Produces trustworthy, evidence-based reports







# Scoring Methodology

The AI Writing Analyzer does not attempt to determine with certainty whether content was written by AI.

Instead, it measures how strongly a document exhibits characteristics commonly associated with AI-generated writing.

Each analyzer produces an AI-Likeness Score between:

```text
0 = Strongly Human-Like
100 = Strongly AI-Like
```

All signal scores are normalized before entering the scoring engine.

---

# Basic Mode Scoring

Used when Ollama is unavailable.

## Signal Weights

| Signal                 | Weight |
| ---------------------- | ------ |
| Burstiness             | 25%    |
| Vocabulary Richness    | 20%    |
| Structural Consistency | 15%    |
| Repetition Analysis    | 15%    |
| Readability Analysis   | 10%    |
| AI Phrase Fingerprints | 10%    |
| Formality Analysis     | 5%     |

Formula:

```python
final_score = (
    burstiness * 0.25 +
    vocabulary * 0.20 +
    structure * 0.15 +
    repetition * 0.15 +
    readability * 0.10 +
    ai_phrases * 0.10 +
    formality * 0.05
)
```

---

# Advanced Mode Scoring

Used when Ollama is installed.

## Signal Weights

| Signal                 | Weight |
| ---------------------- | ------ |
| Perplexity             | 40%    |
| Burstiness             | 15%    |
| Vocabulary Richness    | 10%    |
| Structural Consistency | 10%    |
| Repetition Analysis    | 10%    |
| Readability Analysis   | 5%     |
| AI Phrase Fingerprints | 5%     |
| Formality Analysis     | 5%     |

Formula:

```python
final_score = (
    perplexity * 0.40 +
    burstiness * 0.15 +
    vocabulary * 0.10 +
    structure * 0.10 +
    repetition * 0.10 +
    readability * 0.05 +
    ai_phrases * 0.05 +
    formality * 0.05
)
```

---

# Signal Definitions

## Burstiness Analysis

Purpose:

Measure variation in sentence lengths.

Human writing generally exhibits greater variation.

Formula:

```python
sentence_lengths = [len(sentence.split()) for sentence in sentences]

variance = statistics.stdev(sentence_lengths)
```

Normalization:

| Variance | AI Score |
| -------- | -------- |
| > 15     | 10       |
| 10–15    | 30       |
| 5–10     | 70       |
| < 5      | 95       |

---

## Vocabulary Richness

Purpose:

Measure lexical diversity.

Formula:

```python
type_token_ratio = unique_words / total_words
```

Normalization:

| TTR       | AI Score |
| --------- | -------- |
| > 0.70    | 15       |
| 0.55–0.70 | 40       |
| 0.40–0.55 | 70       |
| < 0.40    | 90       |

---

## Repetition Analysis

Purpose:

Measure repeated language patterns.

Checks:

* Repeated bigrams
* Repeated trigrams
* Repeated sentence openings

Formula:

```python
repetition_ratio = repeated_phrases / total_phrases
```

Normalization:

| Repetition Level | AI Score |
| ---------------- | -------- |
| Low              | 10       |
| Medium           | 50       |
| High             | 90       |

---

## Structural Consistency

Purpose:

Measure paragraph uniformity.

Formula:

```python
paragraph_lengths = [word_count(paragraph)]

variance = statistics.stdev(paragraph_lengths)
```

Interpretation:

High variance:

More human-like.

Low variance:

More AI-like.

---

## Readability Analysis

Metrics:

* Flesch Reading Ease
* Flesch-Kincaid Grade

Library:

```python
textstat
```

Weight remains intentionally low because readability alone is not a strong AI indicator.

---

## AI Phrase Fingerprints

Track phrases commonly found in AI-generated writing.

Examples:

```python
AI_PHRASES = [
    "furthermore",
    "additionally",
    "moreover",
    "in conclusion",
    "it is important to note",
    "overall",
    "as we have seen",
    "in today's world"
]
```

Formula:

```python
occurrences / total_words
```

---

## Formality Analysis

Measures:

* Contractions
* Conversational wording
* Academic tone

Examples:

Human-like:

```text
can't
don't
well
actually
```

AI-like:

```text
cannot
do not
therefore
thus
```

---

## Perplexity Analysis

Advanced Mode Only

Purpose:

Measure text predictability using a local language model.

Powered by:

* Ollama
* Llama 3
* Mistral
* Gemma

Normalization:

| Perplexity | AI Score |
| ---------- | -------- |
| > 60       | 10       |
| 30–60      | 50       |
| < 30       | 90       |

Lower perplexity indicates more predictable text.

More predictable text is generally more AI-like.

---

# Confidence Engine

Confidence is calculated independently from AI likelihood.

Purpose:

Measure agreement between analyzers.

Example:

```python
signals = [
    80,
    82,
    79,
    85,
    81
]
```

High agreement:

High confidence.

Example:

```python
signals = [
    20,
    85,
    30,
    70,
    40
]
```

Low agreement:

Low confidence.

Suggested implementation:

```python
confidence = 100 - statistics.stdev(signal_scores)
```

Normalized:

| Confidence Score | Label  |
| ---------------- | ------ |
| 0–40             | Low    |
| 41–70            | Medium |
| 71–100           | High   |

---

# Risk Categories

Final score classification:

| Score  | Category             |
| ------ | -------------------- |
| 0–30   | Likely Human         |
| 31–60  | Mixed Indicators     |
| 61–80  | Likely AI-Assisted   |
| 81–100 | Strong AI Indicators |

---

# Explainability Engine

Every result must include the most influential signals.

Example:

```text
Top Contributing Factors

+ Low perplexity
+ Uniform paragraph structure
+ Repeated transition phrases
+ Low sentence variance
```

The system should never return only a percentage score.

Every score must include supporting evidence.

---

# Sample Advanced Output

```text
================================================

AI Writing Analyzer

================================================

Mode: Advanced

AI Likelihood: 74%

Risk Level: Likely AI-Assisted

Confidence: High

Signal Breakdown

Perplexity ............ 82
Burstiness ............ 70
Vocabulary ............ 66
Structure ............. 75
Repetition ............ 68
Readability ........... 55
AI Phrases ............ 80
Formality ............. 62

Top Contributors

+ Low perplexity
+ Uniform paragraph structure
+ Repeated transition phrases

================================================
```
