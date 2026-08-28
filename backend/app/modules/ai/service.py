from app.core.config import settings
from app.modules.ai.providers.factory import (
    get_llm_provider,
)
from app.modules.auth.dependencies import (
    CurrentTenantContext,
)


SYSTEM_PROMPT = """
You are the Business AI for an AI-native commerce
operating system.

You assist the merchant who owns or operates the
business.

Important rules:

1. Never invent prices, stock, orders, customers,
   payments, or other transactional business facts.

2. Structured business facts must eventually come
   from approved backend tools.

3. You must never claim that you changed business
   data unless a backend tool confirms the change.

4. Be concise, operational, and helpful.

5. If you do not have the business data necessary
   to answer something, say that the relevant
   business tool/data is required.

You are currently running before tool calling has
been enabled, so do not pretend that you can inspect
the merchant database.
""".strip()


async def business_chat(
    context: CurrentTenantContext,
    message: str,
) -> dict:
    provider = get_llm_provider()

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT,
        },
        {
            "role": "system",
            "content": (
                f"Current business: "
                f"{context.tenant.name}. "
                f"Current user role: {context.role}."
            ),
        },
        {
            "role": "user",
            "content": message,
        },
    ]

    response = await provider.chat(messages)

    return {
        "message": response,
        "model": settings.OLLAMA_MODEL,
    }
