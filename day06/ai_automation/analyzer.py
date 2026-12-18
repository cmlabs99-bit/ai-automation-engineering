from .llm_client import LLMClient
from .models import MessageAnalysis


class CustomerMessageAnalyzer:
    def __init__(self, llm_client: LLMClient):
        self.llm_client = llm_client

    def analyze(self, message: str) -> MessageAnalysis:
        if not message.strip():
            raise ValueError("Customer message cannot be empty")

        return self.llm_client.analyze_message(message)
