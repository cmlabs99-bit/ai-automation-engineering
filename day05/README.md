
# Python Automation Toolkit — Day 5

A command-line automation application built with Python,
asyncio, httpx, argparse, and pytest.

## Features

- Concurrent asynchronous HTTP requests
- Retry handling with exponential backoff
- HTTP 429 and temporary server error handling
- Configurable concurrency and retry attempts
- JSON result reporting
- Partial failure handling
- Automated tests with pytest
- GitHub Actions CI

## Requirements

- Python 3.14
- pip

## Installation

From the repository root:

```bash
python3 -m venv .venv
source .venv/bin/activate

pip install -r day05/requirements.txt
```

## Run the CLI

From the day05 directory:

```bash
cd day05

python -m automation_tool \
  --ids 1 2 3 4 5 \
  --concurrency 3 \
  --retries 3 \
  --output reports/results.json
```

The application retrieves task data from JSONPlaceholder.

## Command-line options

| Option | Description |
|---|---|
| --ids | One or more task IDs |
| --concurrency | Maximum concurrent requests |
| --retries | Maximum attempts per request |
| --output | Optional JSON report path |

## Run Tests

```bash
cd day05
python -m pytest -v
```

## Architecture

- config.py — Configuration and validation
- runner.py — Asynchronous automation orchestration
- reporter.py — JSON reporting
- __main__.py — Command-line interface
- tests/ — Automated tests

The runner currently reuses ReliableAPIClient
from the Day 4 module.

## Error Handling

Individual API failures are collected without stopping
the rest of the batch.

The CLI returns exit code 1 if any request fails, while
still saving the JSON report when requested.

## CI/CD

GitHub Actions runs automated test jobs for Days 2–5.

## Future Improvements

- Package the HTTP client as a reusable library
- Add structured logging
- Support custom API endpoints
- Add integration tests and coverage reports
- Improve API response validation
```
