# Day 9 — Retrieval-Augmented Generation (RAG)

A document-based question-answering application built
with Python and the OpenAI API.

## Overview

This project demonstrates how Retrieval-Augmented
Generation combines semantic document retrieval with
AI-generated answers.

Instead of relying exclusively on general model knowledge,
the application retrieves relevant excerpts from local
documents and uses them as supporting context.

## Features

- Text and Markdown document loading
- Document metadata preservation
- Overlapping character-based chunking
- OpenAI text embeddings
- In-memory vector storage
- Cosine similarity search
- Top-K document retrieval
- AI-generated answers grounded in retrieved excerpts
- Source references
- Input validation and error handling
- Automated tests using pytest

## Technology Stack

- Python 3.12+
- OpenAI Python SDK
- Pydantic
- python-dotenv
- pytest

## Architecture

```text
        Local Documents
              |
              v
        Document Loader
              |
              v
         Text Chunker
              |
              v
       OpenAI Embeddings
              |
              v
         Vector Store
              |
              |
User Question |
      |       |
      v       |
Query Embedding
      |       |
      +-------+
          |
          v
     Similarity Search
          |
          v
    Relevant Documents
          |
          v
      OpenAI Model
          |
          v
    Grounded AI Answer
```

## Project Structure

```text
day09/
├── documents/
│   ├── account.md
│   ├── billing.md
│   └── technical.txt
├── rag_app/
│   ├── __init__.py
│   ├── __main__.py
│   ├── loader.py
│   ├── chunker.py
│   ├── embeddings.py
│   ├── vector_store.py
│   └── rag.py
├── tests/
│   ├── test_loader.py
│   ├── test_chunker.py
│   ├── test_vector_store.py
│   └── test_rag.py
├── requirements.txt
├── pytest.ini
└── README.md
```

## Installation

From the repository root:

```bash
python3 -m venv .venv

source .venv/bin/activate

python -m pip install -r day09/requirements.txt
```

## API Configuration

Day 9 reuses the OpenAI API configuration
from Day 6.

Create the following file:

```text
day06/.env
```

Example:

```dotenv
OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL=your_accessible_model
```

Do not commit API credentials.

Real OpenAI API requests may incur charges.

## Running the RAG Application

Navigate to the Day 9 directory:

```bash
cd day09
```

Run the following Python example:

```bash
PYTHONPATH=../day06:$PYTHONPATH python - <<'PY'
from pathlib import Path
from dotenv import load_dotenv

from ai_automation.config import AIConfig
from rag_app.embeddings import EmbeddingClient
from rag_app.rag import RAGApplication

load_dotenv(Path.cwd().parent / "day06" / ".env")

config = AIConfig.from_env()

app = RAGApplication(
    embedding_client=EmbeddingClient(
        api_key=config.api_key
    ),
    model=config.model,
    api_key=config.api_key,
)

indexed = app.index_documents(
    directory="documents",
    chunk_size=200,
    chunk_overlap=40,
)

print("Indexed chunks:", indexed)

result = app.ask(
    "How many days do I have to request a refund?",
    top_k=3,
)

print("\nAnswer:")
print(result.answer)

print("\nSources:")
for source in result.sources:
    print("-", source)
PY
```

Expected answer:

Customers can request a refund within
14 days of their original purchase.

The exact wording may vary.

## Sample Documents

### Billing

Contains payment failure instructions and refund policies.

### Account

Contains password reset and account security instructions.

### Technical Support

Contains file upload and application performance guidance.

## Semantic Search

The project uses OpenAI's
`text-embedding-3-small` embedding model.

By default, it produces 1,536-dimensional vectors.

Cosine similarity is used to rank relevant chunks.

## Automated Tests

Run:

```bash
cd day09

python -m pytest -v
```

Expected:

```text
38 passed
```

Automated tests use fake API clients and
do not require OpenAI API access.

## Retrieval Evaluation

The project includes a basic retrieval test
that checks whether an expected document
appears among retrieved results.

This is a controlled test using fake embeddings,
not a comprehensive semantic retrieval evaluation.

## Limitations

- Vector data is stored in memory.
- Documents are indexed again after restarting.
- Chunking uses character boundaries.
- Search performs a linear scan.
- Retrieval results can include irrelevant content.
- Generated citations are not independently verified.
- No persistent vector database is implemented.
- No production authentication or authorization.
- The module does not yet expose a command-line interface.

## Future Improvements

- Persistent vector storage
- PostgreSQL with pgvector
- Sentence-aware and semantic chunking
- Hybrid keyword and vector search
- Reranking
- Retrieval evaluation datasets
- Citation verification
- RAG observability and monitoring
- Command-line and API interfaces
