import os
from dataclasses import dataclass

from dotenv import load_dotenv


@dataclass
class AIConfig:
    api_key: str
    model: str

    @classmethod
    def from_env(cls):
        load_dotenv()

        api_key = os.getenv("OPENAI_API_KEY")
        model = os.getenv("OPENAI_MODEL", "gpt-6.2-sol")

        if not api_key:
            raise ValueError(
                "OPENAI_API_KEY is missing. Check your .env file."
            )

        return cls(
            api_key=api_key,
            model=model,
        )
