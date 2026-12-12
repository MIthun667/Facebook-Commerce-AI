from typing import Any

import httpx

from app.core.config import settings
from app.modules.ai.providers.base import LLMProvider


class OllamaProvider(LLMProvider):
    def __init__(self):
        self.base_url = settings.OLLAMA_BASE_URL
        self.model = settings.OLLAMA_MODEL

    async def chat(
        self,
        messages: list[dict],
    ) -> str:
        result = await self.chat_with_tools(
            messages=messages,
            tools=[],
        )

        return result["content"]

    async def chat_with_tools(
        self,
        messages: list[dict],
        tools: list[dict],
    ) -> dict[str, Any]:
        if not self.model:
            raise RuntimeError(
                "OLLAMA_MODEL is not configured."
            )

        payload: dict[str, Any] = {
            "model": self.model,
            "messages": messages,
            "stream": False,
        }

        if tools:
            payload["tools"] = tools

        async with httpx.AsyncClient(
            timeout=120.0,
        ) as client:
            response = await client.post(
                f"{self.base_url}/api/chat",
                json=payload,
            )

            response.raise_for_status()

            data = response.json()

        message = data.get(
            "message",
            {},
        )

        return {
            "role": message.get(
                "role",
                "assistant",
            ),
            "content": message.get(
                "content",
                "",
            ),
            "tool_calls": message.get(
                "tool_calls",
                [],
            ),
            "raw": data,
        }
