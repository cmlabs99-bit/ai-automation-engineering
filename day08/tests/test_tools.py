import pytest

from tool_agent.tools import (
    get_ticket_status,
    get_customer_info,
    search_knowledge_base,
)

from tool_agent.registry import execute_tool


def test_get_ticket_status():
    result = get_ticket_status(1024)

    assert result["ticket_id"] == 1024
    assert result["status"] == "in_progress"


def test_get_customer_info():
    result = get_customer_info(101)

    assert result["name"] == "Alice Johnson"
    assert result["plan"] == "Premium"


def test_search_knowledge_base():
    result = search_knowledge_base(
        "How do I resolve a payment failure?"
    )

    assert result["count"] == 1
    assert result["matches"][0]["keyword"] == "payment"


def test_missing_ticket():
    result = get_ticket_status(9999)

    assert result["error"] == "Ticket not found"


@pytest.mark.parametrize(
    "tool_name,arguments",
    [
        ("delete_all_customers", {}),
        ("get_ticket_status", {"ticket_id": "1024"}),
        ("get_ticket_status", {"ticket_id": -1}),
        ("get_ticket_status", {"ticket_id": True}),
        (
            "get_ticket_status",
            {"ticket_id": 1024, "admin": True},
        ),
        ("search_knowledge_base", {"query": ""}),
    ],
)
def test_registry_rejects_invalid_requests(
    tool_name,
    arguments,
):
    result = execute_tool(tool_name, arguments)

    assert result["success"] is False
    assert "error" in result


def test_registry_executes_valid_tool():
    result = execute_tool(
        "get_ticket_status",
        '{"ticket_id": 1024}',
    )

    assert result["success"] is True
    assert result["tool"] == "get_ticket_status"
    assert result["result"]["status"] == "in_progress"


def test_registry_rejects_malformed_json():
    result = execute_tool(
        "get_ticket_status",
        '{"ticket_id": 1024',
    )

    assert result["success"] is False
