from pydantic import BaseModel, Field


class BusinessChatRequest(BaseModel):
    message: str = Field(
        min_length=1,
        max_length=10000,
    )


class BusinessChatResponse(BaseModel):
    message: str
    model: str
