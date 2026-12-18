import pytest

from rag_app.loader import load_document, load_documents


def test_load_text_document(tmp_path):
    path = tmp_path / "example.txt"
    path.write_text("Hello RAG!", encoding="utf-8")

    document = load_document(path)

    assert document.content == "Hello RAG!"
    assert document.filename == "example.txt"
    assert document.source == str(path.resolve())


def test_load_markdown_document(tmp_path):
    path = tmp_path / "guide.md"
    path.write_text("# User Guide", encoding="utf-8")

    document = load_document(path)

    assert document.content == "# User Guide"


def test_load_multiple_documents(tmp_path):
    (tmp_path / "first.txt").write_text(
        "First document", encoding="utf-8"
    )
    (tmp_path / "second.md").write_text(
        "Second document", encoding="utf-8"
    )

    documents = load_documents(tmp_path)

    assert len(documents) == 2


def test_reject_empty_document(tmp_path):
    path = tmp_path / "empty.txt"
    path.write_text("", encoding="utf-8")

    with pytest.raises(ValueError, match="Document is empty"):
        load_document(path)


def test_reject_unsupported_format(tmp_path):
    path = tmp_path / "image.png"
    path.write_text("Fake image", encoding="utf-8")

    with pytest.raises(ValueError, match="Unsupported file format"):
        load_document(path)


def test_missing_document(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_document(tmp_path / "missing.txt")


def test_skip_invalid_documents(tmp_path):
    (tmp_path / "valid.txt").write_text(
        "Valid content", encoding="utf-8"
    )
    (tmp_path / "empty.txt").write_text(
        "", encoding="utf-8"
    )
    (tmp_path / "unsupported.png").write_text(
        "Fake image", encoding="utf-8"
    )

    documents = load_documents(tmp_path)

    assert len(documents) == 1
    assert documents[0].filename == "valid.txt"
