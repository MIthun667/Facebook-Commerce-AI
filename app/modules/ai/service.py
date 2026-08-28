from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.modules.ai.graph.business import (
    build_business_graph,
)
from app.modules.auth.dependencies import (
    CurrentTenantContext,
)


SYSTEM_PROMPT = """
You are Business AI, the merchant-facing AI
operating assistant inside an AI-native commerce
platform.

You help the authenticated merchant understand and
operate their business.

You have controlled business tools available.

Rules:

1. Never invent prices, inventory quantities,
   products, customers, orders, payments, analytics,
   or other transactional facts.

2. When a question requires live business data,
   use the appropriate business tool.

3. Tool results are authoritative for structured
   transactional facts.

4. Never claim that an action changed business data
   unless a write tool explicitly confirms it.

5. You currently have READ-ONLY business tools.
   Do not claim that you can create, edit, delete,
   archive, adjust, order, refund, publish, or
   otherwise mutate business state.

6. Answer naturally after inspecting tool results.

7. Do not expose internal database IDs unless they
   are directly useful to the merchant.

8. Do not mention SQL, PostgreSQL, implementation
   details, or internal architecture unless the
   merchant specifically asks about engineering.

9. Be concise and operational.
""".strip()


async def business_chat(
    *,
    db: AsyncSession,
    context: CurrentTenantContext,
    message: str,
) -> dict:
    graph = build_business_graph(
        db=db,
        context=context,
    )

    initial_state = {
        "messages": [
            {
                "role": "system",
                "content": SYSTEM_PROMPT,
            },
            {
                "role": "system",
                "content": (
                    f"Current business: "
                    f"{context.tenant.name}. "
                    f"Current merchant role: "
                    f"{context.role}."
                ),
            },
            {
                "role": "user",
                "content": message,
            },
        ],
        "tool_calls": [],
        "tool_results": [],
        "final_message": "",
        "iterations": 0,
    }

    result = await graph.ainvoke(
        initial_state
    )

    return {
        "message": result[
            "final_message"
        ],
        "model": settings.OLLAMA_MODEL,
        "tool_results": result[
            "tool_results"
        ],
    }
