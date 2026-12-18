import json
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

from .registry import execute_tool


# Load existing Day 6 API configuration.
PROJECT_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(PROJECT_ROOT / "day06" / ".env")


TOOL_DEFINITIONS = [
    {
        "type": "function",
        "name": "get_ticket_status",
        "description": (
            "Retrieve the current status and subject "
            "of a customer support ticket."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "ticket_id": {
                    "type": "integer",
                    "description": "Support ticket ID",
                }
            },
            "required": ["ticket_id"],
            "additionalProperties": False,
        },
        "strict": True,
    },
    {
        "type": "function",
        "name": "get_customer_info",
        "description": (
            "Retrieve fictional customer information "
            "using a customer ID."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "customer_id": {
                    "type": "integer",
                    "description": "Customer ID",
                }
            },
            "required": ["customer_id"],
            "additionalProperties": False,
        },
        "strict": True,
    },
    {
        "type": "function",
        "name": "search_knowledge_base",
        "description": (
            "Search fictional customer support documentation "
            "for troubleshooting information."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "Support issue search query",
                }
            },
            "required": ["query"],
            "additionalProperties": False,
        },
        "strict": True,
    },
]


class AIAgent:
    def __init__(
        self,
        model: str,
        api_key: str | None = None,
        max_tool_rounds: int = 3,
        client=None,
    ):
        if max_tool_rounds < 1:
            raise ValueError("max_tool_rounds must be positive")

        self.model = model
        self.max_tool_rounds = max_tool_rounds

        self.client = client or OpenAI(
            api_key=api_key,
            timeout=30.0,
            max_retries=2,
        )

    def run(self, message: str) -> str:
        if not isinstance(message, str) or not message.strip():
            raise ValueError("Message cannot be empty")

        response = self.client.responses.create(
            model=self.model,
            instructions=(
                "You are a customer support assistant. "
                "Use available tools to answer questions about "
                "tickets, customers, and support documentation. "
                "Only use information returned by the tools. "
                "Never invent ticket statuses or customer details. "
                "All customer data in this exercise is fictional."
            ),
            input=message,
            tools=TOOL_DEFINITIONS,
            tool_choice="auto",
        )

        for _ in range(self.max_tool_rounds):
            tool_calls = [
                item
                for item in response.output
                if item.type == "function_call"
            ]

            if not tool_calls:
                return response.output_text

            tool_outputs = []

            for call in tool_calls:
                result = execute_tool(
                    call.name,
                    call.arguments,
                )

                print(
                    f"Tool executed: {call.name} "
                    f"| Success: {result['success']}"
                )

                tool_outputs.append({
                    "type": "function_call_output",
                    "call_id": call.call_id,
                    "output": json.dumps(result),
                })

            response = self.client.responses.create(
                model=self.model,
                previous_response_id=response.id,
                input=tool_outputs,
                tools=TOOL_DEFINITIONS,
                tool_choice="auto",
            )

        # Do not silently ignore pending tool requests.
        if any(
            item.type == "function_call"
            for item in response.output
        ):
            raise RuntimeError(
                "Agent exceeded maximum tool-calling rounds"
            )

        return response.output_text
