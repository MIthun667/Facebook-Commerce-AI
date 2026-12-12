from typing import Any, TypedDict


class BusinessAgentState(TypedDict):
    messages: list[dict[str, Any]]
    tool_calls: list[dict[str, Any]]
    tool_results: list[dict[str, Any]]
    final_message: str
    iterations: int
