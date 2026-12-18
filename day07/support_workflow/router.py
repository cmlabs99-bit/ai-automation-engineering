from dataclasses import dataclass

from typing import Literal


Category = Literal[
    "billing",
    "technical",
    "account",
    "general",
]

Priority = Literal[
    "low",
    "medium",
    "high",
]


@dataclass(frozen=True)
class RoutingDecision:
    department: str
    queue: str
    requires_escalation: bool


DEPARTMENT_MAP = {
    "billing": "Billing Team",
    "technical": "Technical Support",
    "account": "Account Support",
    "general": "General Support",
}


QUEUE_MAP = {
    "high": "urgent",
    "medium": "normal",
    "low": "low",
}


def route_message(
    category: Category,
    priority: Priority,
) -> RoutingDecision:

    if category not in DEPARTMENT_MAP:
        raise ValueError(
            f"Unsupported category: {category}"
        )

    if priority not in QUEUE_MAP:
        raise ValueError(
            f"Unsupported priority: {priority}"
        )

    department = DEPARTMENT_MAP[category]

    queue = QUEUE_MAP[priority]

    requires_escalation = priority == "high"

    return RoutingDecision(
        department=department,
        queue=queue,
        requires_escalation=requires_escalation,
    )
