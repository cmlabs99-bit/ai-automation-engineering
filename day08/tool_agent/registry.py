import json

from pydantic import BaseModel, ConfigDict, Field, ValidationError

from .tools import (
    get_ticket_status,
    get_customer_info,
    search_knowledge_base,
)


# Define allowed argument structures.

class TicketArgs(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")

    ticket_id: int = Field(gt=0)


class CustomerArgs(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")

    customer_id: int = Field(gt=0)


class SearchArgs(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")

    query: str = Field(min_length=1)


# Explicitly allowlisted tools.

ALLOWED_TOOLS = {
    "get_ticket_status": (
        get_ticket_status,
        TicketArgs,
    ),
    "get_customer_info": (
        get_customer_info,
        CustomerArgs,
    ),
    "search_knowledge_base": (
        search_knowledge_base,
        SearchArgs,
    ),
}


def execute_tool(
    tool_name: str,
    arguments: str | dict,
) -> dict:
    """
    Execute an approved tool after validating arguments.

    arguments can be either:
    - A JSON string
    - A Python dictionary
    """

    if tool_name not in ALLOWED_TOOLS:
        return {
            "tool": tool_name,
            "success": False,
            "error": f"Tool not allowed: {tool_name}",
        }

    function, argument_model = ALLOWED_TOOLS[tool_name]

    try:
        if isinstance(arguments, str):
            arguments = json.loads(arguments)

        if not isinstance(arguments, dict):
            raise ValueError(
                "Tool arguments must be a JSON object"
            )

        validated = argument_model.model_validate(arguments)

        result = function(**validated.model_dump())

        return {
            "tool": tool_name,
            "success": True,
            "result": result,
        }

    except (ValueError, TypeError, ValidationError) as error:
        return {
            "tool": tool_name,
            "success": False,
            "error": str(error),
        }
