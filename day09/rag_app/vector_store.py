import math

from dataclasses import dataclass

from .chunker import DocumentChunk


@dataclass(frozen=True)
class SearchResult:
    """A document chunk with its similarity score."""

    chunk: DocumentChunk
    score: float


def cosine_similarity(
    vector_a: list[float],
    vector_b: list[float],
) -> float:
    """Calculate cosine similarity between two vectors."""

    if not vector_a or not vector_b:
        raise ValueError("Vectors cannot be empty")

    if len(vector_a) != len(vector_b):
        raise ValueError(
            "Vectors must have the same dimensions"
        )

    if not all(
        isinstance(value, (int, float))
        and not isinstance(value, bool)
        and math.isfinite(value)
        for value in vector_a + vector_b
    ):
        raise ValueError(
            "Vectors must contain only finite numbers"
        )

    dot_product = math.fsum(
        a * b
        for a, b in zip(vector_a, vector_b)
    )

    magnitude_a = math.hypot(*vector_a)
    magnitude_b = math.hypot(*vector_b)

    if magnitude_a == 0 or magnitude_b == 0:
        raise ValueError(
            "Cannot calculate similarity with a zero vector"
        )

    similarity = dot_product / (
        magnitude_a * magnitude_b
    )

    return max(-1.0, min(1.0, similarity))


class VectorStore:
    """Store document embeddings and perform similarity search."""

    def __init__(self):
        self._entries = []
        self._dimensions = None

    def add(
        self,
        chunk: DocumentChunk,
        embedding: list[float],
    ) -> None:
        """Add one document chunk and its embedding."""

        if not isinstance(chunk, DocumentChunk):
            raise TypeError(
                "chunk must be a DocumentChunk"
            )

        if not isinstance(embedding, list) or not embedding:
            raise ValueError(
                "Embedding must be a non-empty list"
            )

        if not all(
            isinstance(value, (int, float))
            and not isinstance(value, bool)
            and math.isfinite(value)
            for value in embedding
        ):
            raise ValueError(
                "Embedding must contain only finite numbers"
            )

        if math.hypot(*embedding) == 0:
            raise ValueError(
                "Embedding cannot be a zero vector"
            )

        if self._dimensions is None:
            self._dimensions = len(embedding)

        elif len(embedding) != self._dimensions:
            raise ValueError(
                "Embedding dimensions do not match the store"
            )

        self._entries.append(
            (chunk, embedding.copy())
        )

    def add_many(
        self,
        chunks: list[DocumentChunk],
        embeddings: list[list[float]],
    ) -> None:
        """Add multiple chunks and embeddings."""

        if len(chunks) != len(embeddings):
            raise ValueError(
                "Chunks and embeddings must have the same length"
            )

        for chunk, embedding in zip(chunks, embeddings):
            self.add(chunk, embedding)

    def search(
        self,
        query_embedding: list[float],
        top_k: int = 3,
    ) -> list[SearchResult]:
        """Return the most similar document chunks."""

        if (
            not isinstance(top_k, int)
            or isinstance(top_k, bool)
            or top_k <= 0
        ):
            raise ValueError("top_k must be a positive integer")

        if not self._entries:
            return []

        results = []

        for chunk, embedding in self._entries:
            score = cosine_similarity(
                query_embedding,
                embedding,
            )

            results.append(
                SearchResult(
                    chunk=chunk,
                    score=score,
                )
            )

        results.sort(
            key=lambda result: result.score,
            reverse=True,
        )

        return results[:top_k]

    def __len__(self) -> int:
        return len(self._entries)
