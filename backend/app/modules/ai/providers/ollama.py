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
        if not self.model:
            raise RuntimeError(
                "OLLAMA_MODEL is not configured."
            )

        async with httpx.AsyncClient(
            timeout=120.0
        ) as client:
            response = await client.post(
                f"{self.base_url}/api/chat",
                json={
                    "model": self.model,
                    "messages": messages,
                    "stream": False,
                },
            )

            response.raise_for_status()

            data = response.json()

            return data["message"]["content"]
