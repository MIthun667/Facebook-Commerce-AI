from typing import Any

from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.ai.tools.commerce import (
    get_inventory_tool,
    get_product_tool,
    list_products_tool,
)
from app.modules.auth.dependencies import (
    CurrentTenantContext,
)


class ToolExecutionError(Exception):
    pass


async def execute_business_tool(
    *,
    tool_name: str,
    arguments: dict[str, Any],
    db: AsyncSession,
    context: CurrentTenantContext,
) -> dict[str, Any]:
    if tool_name == "list_products":
        return await list_products_tool(
            db,
            context,
        )

    if tool_name == "get_product":
        return await get_product_tool(
            db,
            context,
            arguments.get(
                "query",
                "",
            ),
        )

    if tool_name == "get_inventory":
        return await get_inventory_tool(
            db,
            context,
            arguments.get(
                "query",
                "",
            ),
        )

    raise ToolExecutionError(
        f"Unknown or unauthorized tool: "
        f"{tool_name}"
    )
