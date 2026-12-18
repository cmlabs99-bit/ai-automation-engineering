# Day 7 — AI Customer Support Workflow

A multi-step AI automation application built with Python.

The application combines LLM-powered message analysis with deterministic
business rules to route customer support requests.

## Features

- OpenAI-powered customer message classification
- Structured output validation using Pydantic
- Deterministic department routing
- Priority-based escalation
- Workflow state management
- Sequential batch processing
- Failure isolation
- JSON workflow reporting
- Command-line interface
- Automated tests with pytest
- GitHub Actions CI

## Technology Stack

- Python 3.12+
- OpenAI Responses API
- Pydantic
- pytest
- python-dotenv

## Architecture

```text
Customer Message
       |
       v
Day 6 AI Analyzer
       |
       v
Validated MessageAnalysis
       |
       v
Day 7 Workflow Orchestrator
       |
       v
Routing Engine
       |
       v
Workflow Result
       |
       v
JSON Report
```

## Project Structure

```text
day07/
├── support_workflow/
│   ├── __init__.py
│   ├── __main__.py
│   ├── config.py
│   ├── router.py
│   ├── workflow.py
│   └── reporter.py
├── tests/
│   ├── test_router.py
│   └── test_workflow.py
├── requirements.txt
├── pytest.ini
└── README.md
```

## Installation

From the repository root:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r day07/requirements.txt
```

Day 7 reuses the AI analyzer implemented in Day 6.

## API Configuration

Create a `.env` file inside `day06` containing:

```dotenv
OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL=your_accessible_model
```

Never commit API credentials.

OpenAI API requests may incur usage charges.

## Run the Application

From the Day 7 directory:

```bash
cd day07

python -m support_workflow \
  --message "I was charged twice for my subscription." \
  --output reports/workflow.json
```

## Example Output

```json
{
  "total": 1,
  "completed": 1,
  "failed": 0,
  "results": [
    {
      "message": "I was charged twice for my subscription.",
      "status": "completed",
      "analysis": {
        "category": "billing",
        "priority": "medium",
        "sentiment": "negative",
        "summary": "Customer reports a duplicate charge."
      },
      "routing": {
        "department": "Billing Team",
        "queue": "normal",
        "requires_escalation": false
      },
      "error": null
    }
  ]
}
```

AI-generated classifications may vary.

## Routing Rules

| Category | Department |
|---|---|
| billing | Billing Team |
| technical | Technical Support |
| account | Account Support |
| general | General Support |

| Priority | Queue | Escalation |
|---|---|---|
| high | urgent | Yes |
| medium | normal | No |
| low | low | No |

## Automated Tests

From the Day 7 directory:

```bash
python -m pytest -v
```

All 11 tests use fake analyzers and do not make real API requests.

## CI/CD

GitHub Actions runs independent automated test jobs for Days 2–7.

No OpenAI API key is required for the Day 7 test job.

## Limitations

- Batch processing is sequential.
- Workflow state is held in memory.
- Reports are stored as local JSON files.
- The Day 6 package is imported through a local filesystem path.
- Routing rules are static.
- Failed workflows are recorded but not automatically retried.

## Future Improvements

- Asynchronous batch processing
- Persistent workflow state
- Retry and recovery mechanisms
- Human approval workflows
- Database integration
- Configurable routing rules
- Monitoring and observability
