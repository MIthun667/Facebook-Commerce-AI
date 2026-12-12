from typing import Any

from pydantic import BaseModel, Field


class BusinessChatRequest(BaseModel):
    message: str = Field(
        min_length=1,
        max_length=10000,
    )


class ToolResultResponse(BaseModel):
    tool: str
    arguments: dict[str, Any]
    result: dict[str, Any]


class BusinessChatResponse(BaseModel):
    message: str
    model: str

    tool_results: list[
        ToolResultResponse
    ] = Field(
        default_factory=list
    )
