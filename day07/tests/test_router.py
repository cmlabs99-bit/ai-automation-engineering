import pytest

from support_workflow.router import route_message


@pytest.mark.parametrize(
    "category,priority,department,queue,escalation",
    [
        ("billing", "high", "Billing Team", "urgent", True),
        ("technical", "medium", "Technical Support", "normal", False),
        ("account", "low", "Account Support", "low", False),
        ("general", "high", "General Support", "urgent", True),
    ],
)
def test_valid_routing(
    category,
    priority,
    department,
    queue,
    escalation,
):
    result = route_message(category, priority)

    assert result.department == department
    assert result.queue == queue
    assert result.requires_escalation == escalation


def test_invalid_category():
    with pytest.raises(ValueError, match="Unsupported category"):
        route_message("unknown", "high")


def test_invalid_priority():
    with pytest.raises(ValueError, match="Unsupported priority"):
        route_message("billing", "critical")

