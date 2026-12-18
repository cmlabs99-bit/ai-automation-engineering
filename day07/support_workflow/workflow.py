from dataclasses import dataclass
from typing import Literal, Protocol

from .router import RoutingDecision, route_message


WorkflowStatus = Literal[
    "pending",
    "completed",
    "failed",
]


class MessageAnalyzer(Protocol):
    def analyze(self, message: str):
        ...


@dataclass
class WorkflowResult:
    message: str
    status: WorkflowStatus
    analysis: dict | None = None
    routing: RoutingDecision | None = None
    error: str | None = None


class SupportWorkflow:
    def __init__(self, analyzer: MessageAnalyzer):
        self.analyzer = analyzer

    def process(self, message: str) -> WorkflowResult:
        result = WorkflowResult(
            message=message,
            status="pending",
        )

        try:
            if not message.strip():
                raise ValueError("Customer message cannot be empty")

            # Step 1: Analyze the customer message using AI.
            analysis = self.analyzer.analyze(message)

            # Step 2: Store the structured analysis.
            result.analysis = analysis.model_dump()

            # Step 3: Apply deterministic routing rules.
            result.routing = route_message(
                category=analysis.category,
                priority=analysis.priority,
            )

            # Step 4: Mark workflow as completed.
            result.status = "completed"

        except Exception as error:
            result.status = "failed"
            result.error = str(error)

        return result

    def process_batch(
        self,
        messages: list[str],
    ) -> list[WorkflowResult]:
        return [
            self.process(message)
            for message in messages
        ]
