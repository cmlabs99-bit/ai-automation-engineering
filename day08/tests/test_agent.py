import json

from types import SimpleNamespace

import pytest

from tool_agent.agent import AIAgent


def make_tool_call(
    name,
    arguments,
    call_id="call_123",
):
    return SimpleNamespace(
        type="function_call",
        name=name,
        arguments=json.dumps(arguments),
        call_id=call_id,
    )


def make_response(
    response_id,
    output,
    text="",
):
    return SimpleNamespace(
        id=response_id,
        output=output,
        output_text=text,
    )


class FakeResponses:
    def __init__(self, responses):
        self.responses = list(responses)
        self.calls = []

    def create(self, **kwargs):
        self.calls.append(kwargs)

        if not self.responses:
            raise AssertionError(
                "Unexpected additional API request"
            )

        return self.responses.pop(0)


class FakeOpenAIClient:
    def __init__(self, responses):
        self.responses = FakeResponses(responses)


def test_agent_without_tools():
    client = FakeOpenAIClient([
        make_response(
            "resp_1",
            [],
            "Hello! How can I help?",
        ),
    ])

    agent = AIAgent(
        model="test-model",
        client=client,
    )

    answer = agent.run("Hello")

    assert answer == "Hello! How can I help?"
    assert len(client.responses.calls) == 1


def test_agent_executes_ticket_tool():
    client = FakeOpenAIClient([
        make_response(
            "resp_1",
            [
                make_tool_call(
                    "get_ticket_status",
                    {"ticket_id": 1024},
                ),
            ],
        ),
        make_response(
            "resp_2",
            [],
            "Ticket 1024 is in progress.",
        ),
    ])

    agent = AIAgent(
        model="test-model",
        client=client,
    )

    answer = agent.run(
        "What is the status of ticket 1024?"
    )

    assert "in progress" in answer

    assert len(client.responses.calls) == 2

    second_request = client.responses.calls[1]

    assert second_request["previous_response_id"] == "resp_1"

    tool_output = second_request["input"][0]

    assert tool_output["type"] == "function_call_output"
    assert tool_output["call_id"] == "call_123"

    result = json.loads(tool_output["output"])

    assert result["success"] is True
    assert result["result"]["status"] == "in_progress"


def test_agent_handles_multiple_tool_calls():
    client = FakeOpenAIClient([
        make_response(
            "resp_1",
            [
                make_tool_call(
                    "get_ticket_status",
                    {"ticket_id": 1024},
                    "call_ticket",
                ),
            ],
        ),
        make_response(
            "resp_2",
            [
                make_tool_call(
                    "get_customer_info",
                    {"customer_id": 101},
                    "call_customer",
                ),
            ],
        ),
        make_response(
            "resp_3",
            [],
            "Ticket is in progress. Customer has Premium.",
        ),
    ])

    agent = AIAgent(
        model="test-model",
        client=client,
        max_tool_rounds=3,
    )

    answer = agent.run(
        "Check ticket 1024 and its customer."
    )

    assert "Premium" in answer

    assert len(client.responses.calls) == 3

    customer_output = client.responses.calls[2]["input"][0]

    result = json.loads(customer_output["output"])

    assert result["success"] is True
    assert result["result"]["plan"] == "Premium"


def test_agent_rejects_empty_message():
    client = FakeOpenAIClient([])

    agent = AIAgent(
        model="test-model",
        client=client,
    )

    with pytest.raises(
        ValueError,
        match="Message cannot be empty",
    ):
        agent.run("")

    assert len(client.responses.calls) == 0


def test_agent_enforces_tool_round_limit():
    client = FakeOpenAIClient([
        make_response(
            "resp_1",
            [
                make_tool_call(
                    "get_ticket_status",
                    {"ticket_id": 1024},
                ),
            ],
        ),
        make_response(
            "resp_2",
            [
                make_tool_call(
                    "get_ticket_status",
                    {"ticket_id": 1025},
                ),
            ],
        ),
    ])

    agent = AIAgent(
        model="test-model",
        client=client,
        max_tool_rounds=1,
    )

    with pytest.raises(
        RuntimeError,
        match="maximum tool-calling rounds",
    ):
        agent.run("Check several tickets")


def test_agent_rejects_invalid_round_limit():
    with pytest.raises(
        ValueError,
        match="max_tool_rounds must be positive",
    ):
        AIAgent(
            model="test-model",
            client=FakeOpenAIClient([]),
            max_tool_rounds=0,
        )
