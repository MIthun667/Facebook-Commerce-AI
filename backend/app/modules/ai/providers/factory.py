from app.modules.ai.providers.base import LLMProvider
from app.modules.ai.providers.ollama import OllamaProvider


def get_llm_provider() -> LLMProvider:
    return OllamaProvider()
