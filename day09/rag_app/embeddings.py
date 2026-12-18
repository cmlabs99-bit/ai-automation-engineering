from openai import OpenAI


class EmbeddingClient:
    """Generate text embeddings using the OpenAI API."""

    def __init__(
        self,
        api_key: str | None = None,
        model: str = "text-embedding-3-small",
        client=None,
    ):
        self.model = model

        self.client = (
            client
            if client is not None
            else OpenAI(
                api_key=api_key,
                timeout=30.0,
                max_retries=2,
            )
        )

    def embed_text(self, text: str) -> list[float]:
        """Generate an embedding for one text."""

        if not isinstance(text, str) or not text.strip():
            raise ValueError("Text must be a non-empty string")

        response = self.client.embeddings.create(
            model=self.model,
            input=text,
            encoding_format="float",
        )

        return response.data[0].embedding

    def embed_texts(
        self,
        texts: list[str],
    ) -> list[list[float]]:
        """Generate embeddings for multiple texts."""

        if not isinstance(texts, list) or not texts:
            raise ValueError("Texts must be a non-empty list")

        for text in texts:
            if not isinstance(text, str) or not text.strip():
                raise ValueError(
                    "All texts must be non-empty strings"
                )

        response = self.client.embeddings.create(
            model=self.model,
            input=texts,
            encoding_format="float",
        )

        # Preserve input order using embedding indexes.
        ordered_embeddings = sorted(
            response.data,
            key=lambda item: item.index,
        )

        return [
            item.embedding
            for item in ordered_embeddings
        ]
