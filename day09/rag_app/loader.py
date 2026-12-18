from dataclasses import dataclass
from pathlib import Path


SUPPORTED_EXTENSIONS = {".txt", ".md"}


@dataclass(frozen=True)
class Document:
    """Represents a document loaded from disk."""

    content: str
    source: str
    filename: str


def load_document(file_path: str | Path) -> Document:
    """
    Load a text or Markdown document.

    Returns a Document with content and source metadata.
    """

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(
            f"Document not found: {path}"
        )

    if not path.is_file():
        raise ValueError(
            f"Not a regular file: {path}"
        )

    if path.suffix.lower() not in SUPPORTED_EXTENSIONS:
        raise ValueError(
            f"Unsupported file format: {path.suffix}"
        )

    content = path.read_text(encoding="utf-8")

    if not content.strip():
        raise ValueError(
            f"Document is empty: {path}"
        )

    return Document(
        content=content,
        source=str(path.resolve()),
        filename=path.name,
    )


def load_documents(
    directory: str | Path,
) -> list[Document]:
    """
    Load supported documents from a directory.

    Empty documents and unsupported files are skipped.
    """

    folder = Path(directory)

    if not folder.exists():
        raise FileNotFoundError(
            f"Directory not found: {folder}"
        )

    if not folder.is_dir():
        raise ValueError(
            f"Not a directory: {folder}"
        )

    documents = []

    for path in sorted(folder.iterdir()):
        if not path.is_file():
            continue

        if path.suffix.lower() not in SUPPORTED_EXTENSIONS:
            continue

        try:
            document = load_document(path)
            documents.append(document)

        except ValueError as error:
            print(f"Skipping document: {error}")

    return documents
