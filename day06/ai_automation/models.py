from typing import Literal

from pydantic import BaseModel, Field


class MessageAnalysis(BaseModel):
    category: Literal[
        "billing",
        "technical",
        "account",
        "general",
    ]

    priority: Literal[
        "low",
        "medium",
        "high",
    ]

    sentiment: Literal[
        "positive",
        "neutral",
        "negative",
    ]

    summary: str = Field(
        description="A short summary of the customer message"
    )
