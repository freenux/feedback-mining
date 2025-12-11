# Feedback Mining

LLM-powered feedback analysis agent for reading apps using GPT-4.

## Features

- Multi-language feedback analysis (English, Chinese, Japanese, Korean, Spanish, etc.)
- Structured output with categories, sentiment, and severity
- Feature extraction and user intent analysis
- Batch processing support

## Setup

1. Install dependencies:
```bash
uv sync
```

2. Configure environment variables in `.env`:
```
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-4
HTTP_PROXY=http://127.0.0.1:15236
HTTPS_PROXY=http://127.0.0.1:15236
```

## Usage

Run analysis on sample data:
```bash
source .venv/bin/activate
python -m src.main
```

Results are saved to `output/analysis_results.json`.

## Output Format

Each feedback generates:
- `detected_language`: ISO 639-1 code
- `category`: feature_request, pain_point, bug, praise, other
- `severity`: high, medium, low
- `sentiment`: positive, negative, neutral
- `feature_mentioned`: list of app features
- `user_intent`: what the user wants
- `english_summary`: brief summary for aggregation
