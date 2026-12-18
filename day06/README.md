# Day 6 — AI Customer Message Analyzer

A Python command-line application that uses the OpenAI Responses API
to analyze customer support messages and generate structured results.

## Features

- OpenAI API integration
- Secure environment-based configuration
- AI-powered customer message classification
- Structured outputs using Pydantic
- Category, priority, and sentiment detection
- Automatic message summarization
- JSON reporting
- Command-line interface
- Automated unit tests with pytest
- GitHub Actions CI

## Technology Stack

- Python 3.12+
- OpenAI Python SDK
- Pydantic
- python-dotenv
- pytest

## Project Structure

```text
day06/
├── ai_automation/
│   ├── __init__.py
│   ├── __main__.py
│   ├── config.py
│   ├── llm_client.py
│   ├── models.py
│   ├── analyzer.py
│   └── reporter.py
├── tests/
│   └── test_ai_automation.py
├── requirements.txt
├── pytest.ini
└── README.md
```

## Installation

From the repository root:

```bash
python3 -m venv .venv

source .venv/bin/activate

python -m pip install -r day06/requirements.txt
```

## API Configuration

Create a `.env` file inside `day06`:

```dotenv
OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL=your_accessible_model
```

Never commit your actual API key.

OpenAI API usage may incur charges.

## Run the Application

Navigate to Day 6:

```bash
cd day06
```

Analyze a customer message:

```bash
python -m ai_automation \
  --message "My subscription payment failed." \
  --output reports/analysis.json
```

## Example Output

```json
{
  "category": "billing",
  "priority": "medium",
  "sentiment": "neutral",
  "summary": "The customer reports that their subscription payment failed."
}
```

AI classifications may vary.

## Available Categories

- billing
- technical
- account
- general

## Priority Levels

- low
- medium
- high

## Sentiment Values

- positive
- neutral
- negative

## Automated Tests

Run:

```bash
python -m pytest -v
```

The tests use a fake LLM client rather than making real API requests.

This allows testing without API charges.

## CI/CD

GitHub Actions automatically runs tests when code is pushed.

Day 6 tests do not require an OpenAI API key.

## Future Improvements

- Batch message processing
- Asynchronous LLM requests
- Confidence and review workflows
- Integration with customer support systems
- Database persistence
- Multi-step AI workflows
```
