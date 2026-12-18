import pytest

from rag_app.loader import Document
from rag_app.chunker import chunk_document

from rag_app.vector_store import (
    VectorStore,
    cosine_similarity,
)


def make_chunk(content="Example"):
    document = Document(
        content=content,
        source="example.md",
        filename="example.md",
    )
    return chunk_document(document)[0]


def test_identical_vectors():
    assert cosine_similarity(
        [1.0, 0.0],
        [1.0, 0.0],
    ) == pytest.approx(1.0)


def test_orthogonal_vectors():
    assert cosine_similarity(
        [1.0, 0.0],
        [0.0, 1.0],
    ) == pytest.approx(0.0)


def test_opposite_vectors():
    assert cosine_similarity(
        [1.0, 0.0],
        [-1.0, 0.0],
    ) == pytest.approx(-1.0)


def test_add_embedding():
    store = VectorStore()

    store.add(
        make_chunk(),
        [1.0, 0.0],
    )

    assert len(store) == 1


def test_search_ranking():
    store = VectorStore()

    store.add(make_chunk("Billing"), [1.0, 0.0])
    store.add(make_chunk("Account"), [0.0, 1.0])

    results = store.search(
        [0.9, 0.1],
        top_k=2,
    )

    assert len(results) == 2
    assert results[0].chunk.content == "Billing"


def test_empty_store():
    store = VectorStore()

    assert store.search([1.0, 0.0]) == []


@pytest.mark.parametrize(
    "embedding",
    [
        [],
        [0.0, 0.0],
        [1.0, float("nan")],
        [1.0, float("inf")],
        [1.0, True],
    ],
)
def test_invalid_embedding(embedding):
    store = VectorStore()

    with pytest.raises(ValueError):
        store.add(make_chunk(), embedding)


def test_mismatched_dimensions():
    store = VectorStore()

    store.add(make_chunk(), [1.0, 0.0])

    with pytest.raises(ValueError):
        store.add(make_chunk(), [1.0, 0.0, 0.0])


def test_invalid_top_k():
    store = VectorStore()

    store.add(make_chunk(), [1.0, 0.0])

    with pytest.raises(ValueError):
        store.search([1.0, 0.0], top_k=0)
