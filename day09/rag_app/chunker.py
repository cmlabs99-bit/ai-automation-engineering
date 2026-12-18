from dataclasses import dataclass

from .loader import Document


@dataclass(frozen=True)
class DocumentChunk:
    """Represents a searchable section of a document."""

    content: str
    source: str
    filename: str
    chunk_id: str
    start_index: int
    end_index: int


def chunk_document(
    document: Document,
    chunk_size: int = 300,
    chunk_overlap: int = 50,
) -> list[DocumentChunk]:
    """
    Split one document into overlapping character chunks.

    Each chunk preserves the source document's metadata.
    """

    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")

    if chunk_overlap < 0:
        raise ValueError("chunk_overlap cannot be negative")

    if chunk_overlap >= chunk_size:
        raise ValueError(
            "chunk_overlap must be smaller than chunk_size"
        )

    text = document.content

    if not text.strip():
        return []

    chunks = []
    start = 0
    chunk_number = 0

    while start < len(text):
        end = min(start + chunk_size, len(text))

        chunk_text = text[start:end]

        if chunk_text.strip():
            chunks.append(
                DocumentChunk(
                    content=chunk_text,
                    source=document.source,
                    filename=document.filename,
                    chunk_id=f"{document.filename}::chunk-{chunk_number}",
                    start_index=start,
                    end_index=end,
                )
            )

            chunk_number += 1

        if end == len(text):
            break

        start = end - chunk_overlap

    return chunks


def chunk_documents(
    documents: list[Document],
    chunk_size: int = 300,
    chunk_overlap: int = 50,
) -> list[DocumentChunk]:
    """
    Split multiple documents into searchable chunks.
    """

    chunks = []

    for document in documents:
        document_chunks = chunk_document(
            document,
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
        )

        chunks.extend(document_chunks)

    return chunks
