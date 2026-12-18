from types import SimpleNamespace

import pytest

from rag_app.rag import RAGApplication


class FakeEmbeddingClient:
    def embed_texts(self, texts):
        return [
            [1.0, float(index + 1)]
            for index, _ in enumerate(texts)
        ]

    def embed_text(self, text):
        return [1.0, 5.0]


class FakeResponses:
    def __init__(self):
        self.calls = []

    def create(self, **kwargs):
        self.calls.append(kwargs)

        return SimpleNamespace(
            output_text=(
                "Customers can request a refund within "
                "14 days. [Source 1]"
            )
        )


class FakeLLMClient:
    def __init__(self):
        self.responses = FakeResponses()


def create_app():
    return RAGApplication(
        embedding_client=FakeEmbeddingClient(),
        model="fake-model",
        llm_client=FakeLLMClient(),
    )


@pytest.fixture
def documents_dir(tmp_path):
    (tmp_path / "billing.md").write_text(
        "Customers can request a refund within 14 days.",
        encoding="utf-8",
    )

    (tmp_path / "account.md").write_text(
        "Customers can reset their password.",
        encoding="utf-8",
    )

    return tmp_path


def test_index_documents(documents_dir):
    app = create_app()

    count = app.index_documents(
        str(documents_dir)
    )

    assert count == 2
    assert len(app.vector_store) == 2


def test_generate_answer(documents_dir):
    app = create_app()

    app.index_documents(str(documents_dir))

    result = app.ask(
        "How many days do I have to request a refund?"
    )

    assert "14 days" in result.answer
    assert result.question.startswith("How many days")
    assert len(result.retrieved_chunks) == 2


def test_source_metadata(documents_dir):
    app = create_app()

    app.index_documents(str(documents_dir))

    result = app.ask("What is the refund policy?")

    assert "billing.md" in result.sources
    assert "account.md" in result.sources


def test_llm_receives_context(documents_dir):
    app = create_app()

    app.index_documents(str(documents_dir))

    app.ask("What is the refund policy?")

    llm_request = app.llm_client.responses.calls[0]

    assert "Customers can request a refund" in llm_request["input"]
    assert "Filename: billing.md" in llm_request["input"]


def test_empty_question():
    app = create_app()

    with pytest.raises(ValueError, match="Question must"):
        app.ask("")


def test_no_index():
    app = create_app()

    with pytest.raises(ValueError, match="No documents indexed"):
        app.ask("Refund policy?")


def test_invalid_top_k():
    app = create_app()

    with pytest.raises(ValueError, match="top_k must"):
        app.ask("Refund policy?", top_k=0)


def test_reindex_replaces_old_data(documents_dir, tmp_path):
    app = create_app()

    app.index_documents(str(documents_dir))

    second_dir = tmp_path / "new_documents"
    second_dir.mkdir()

    (second_dir / "new.md").write_text(
        "This is a replacement document.",
        encoding="utf-8",
    )

    app.index_documents(str(second_dir))

    assert len(app.vector_store) == 1


def test_retrieval_evaluation(documents_dir):
    """
    Controlled retrieval evaluation.

    Fake embeddings are deterministic and do not
    represent actual semantic meaning.
    """

    app = create_app()

    app.index_documents(str(documents_dir))

    result = app.ask(
        "How many days do I have to request a refund?",
        top_k=2,
    )

    retrieved_filenames = {
        item.chunk.filename
        for item in result.retrieved_chunks
    }

    assert "billing.md" in retrieved_filenames
