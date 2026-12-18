import pytest

from rag_app.loader import Document
from rag_app.chunker import chunk_document, chunk_documents


def make_document(content="A" * 500):
    return Document(
        content=content,
        source="test.md",
        filename="test.md",
    )


def test_chunk_document():
    document = make_document()

    chunks = chunk_document(
        document,
        chunk_size=200,
        chunk_overlap=40,
    )

    assert len(chunks) == 3
    assert len(chunks[0].content) == 200
    assert len(chunks[1].content) == 200
    assert len(chunks[2].content) == 180


def test_chunk_overlap():
    document = make_document()

    chunks = chunk_document(
        document,
        chunk_size=200,
        chunk_overlap=40,
    )

    assert chunks[0].content[-40:] == chunks[1].content[:40]


def test_chunk_metadata():
    document = make_document()

    chunks = chunk_document(document)

    assert chunks[0].filename == "test.md"
    assert chunks[0].source == "test.md"
    assert chunks[0].chunk_id == "test.md::chunk-0"


def test_chunk_multiple_documents():
    documents = [
        make_document("A" * 100),
        make_document("B" * 100),
    ]

    chunks = chunk_documents(
        documents,
        chunk_size=200,
        chunk_overlap=40,
    )

    assert len(chunks) == 2


def test_empty_document():
    document = make_document("")

    assert chunk_document(document) == []


@pytest.mark.parametrize(
    "chunk_size,chunk_overlap",
    [
        (0, 0),
        (200, -1),
        (200, 200),
        (100, 150),
    ],
)
def test_invalid_chunk_configuration(
    chunk_size,
    chunk_overlap,
):
    document = make_document()

    with pytest.raises(ValueError):
        chunk_document(
            document,
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
        )
