# Day 8 — AI Tool-Calling Agent

A Python AI agent that uses the OpenAI Responses API
to request and execute approved Python functions.

## Overview

This project demonstrates how an AI model can interact
with application-controlled tools.

The AI model selects a tool, while Python validates
the arguments and controls execution.

## Features

- OpenAI Responses API integration
- AI function calling
- Python tool registry
- Explicit tool allowlisting
- Pydantic argument validation
- Multi-step tool execution
- Tool-calling round limits
- Command-line interface
- Automated tests with pytest
- GitHub Actions CI

## Technology Stack

- Python 3.12+
- OpenAI Python SDK
- Pydantic
- python-dotenv
- pytest

## Architecture

```text
User Question
     |
     v
OpenAI Model
     |
     v
Tool Selection
     |
     v
Python Tool Registry
     |
     +-- Validate Tool Name
     |
     +-- Validate Arguments
     |
     +-- Execute Approved Function
     |
     v
Tool Result
     |
     v
OpenAI Model
     |
     v
Final Answer
```

## Available Tools

### get_ticket_status

Retrieves fictional support ticket information.

### get_customer_info

Retrieves limited fictional customer information.

### search_knowledge_base

Searches simulated support documentation.

All tools use fictional data.

## Installation

From the repository root:

```bash
python3 -m venv .venv

source .venv/bin/activate

python -m pip install -r day08/requirements.txt
```

## API Configuration

Day 8 reuses the API configuration from Day 6.

Create a file at:

```text
day06/.env
```

Example:

```dotenv
OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL=your_accessible_model
```

Never commit actual API credentials.

OpenAI API calls may incur charges.

## Run the Agent

Navigate to the Day 8 directory:

```bash
cd day08
```

Retrieve a ticket:

```bash
python -m tool_agent \
  --message "What is the status of ticket 1024?"
```

Retrieve customer information:

```bash
python -m tool_agent \
  --message "What subscription plan does customer 101 have?"
```

Search support documentation:

```bash
python -m tool_agent \
  --message "How can I resolve a payment failure?"
```

## Multi-Tool Example

```bash
python -m tool_agent \
  --message "What is the status of ticket 1024, and what subscription plan does its customer have?"
```

The model can request multiple tools to answer
questions requiring information from different sources.

## Tool Execution Security

The application uses an explicit allowlist.

Unsupported tool names are rejected.

Tool arguments are validated using Pydantic.

Unexpected parameters and invalid types are rejected.

The agent also limits the number of tool-calling rounds.

This is a learning implementation, not a complete
production security system. Real customer information
would require authentication and authorization.

## Automated Tests

Run:

```bash
cd day08

python -m pytest -v
```

The project includes 18 automated tests.

Tests use simulated API responses and do not require
real OpenAI API requests.

## CI/CD

GitHub Actions runs independent test jobs
for Days 2–8.

No OpenAI API key is required for the Day 8 tests.

## Limitations

- Uses fictional in-memory records
- Does not implement user authentication
- Does not implement per-user authorization
- Does not persist conversations
- Tool outputs are not independently fact-checked
- Tool-call round limits do not enforce monetary budgets
- API calls may incur usage charges

## Future Improvements

- Persistent agent memory
- Database-backed tools
- Role-based authorization
- Structured execution logging
- Tool execution metrics
- Agent evaluation and monitoring
- Human approval for sensitive actions
- Asynchronous tool execution
