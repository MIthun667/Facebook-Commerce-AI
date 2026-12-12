import json
from typing import Any

from langgraph.graph import END, StateGraph
from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.ai.graph.state import (
    BusinessAgentState,
)
from app.modules.ai.providers.factory import (
    get_llm_provider,
)
from app.modules.ai.tools.definitions import (
    BUSINESS_TOOLS,
)
from app.modules.ai.tools.executor import (
    execute_business_tool,
)
from app.modules.auth.dependencies import (
    CurrentTenantContext,
)


MAX_AGENT_ITERATIONS = 5


def build_business_graph(
    *,
    db: AsyncSession,
    context: CurrentTenantContext,
):
    provider = get_llm_provider()

    async def model_node(
        state: BusinessAgentState,
    ) -> dict[str, Any]:
        result = await provider.chat_with_tools(
            messages=state["messages"],
            tools=BUSINESS_TOOLS,
        )

        tool_calls = result.get(
            "tool_calls",
            [],
        )

        assistant_message = {
            "role": "assistant",
            "content": result.get(
                "content",
                "",
            ),
        }

        if tool_calls:
            assistant_message[
                "tool_calls"
            ] = tool_calls

        return {
            "messages": (
                state["messages"]
                + [assistant_message]
            ),
            "tool_calls": tool_calls,
            "iterations": (
                state["iterations"] + 1
            ),
            "final_message": result.get(
                "content",
                "",
            ),
        }

    async def tool_node(
        state: BusinessAgentState,
    ) -> dict[str, Any]:
        tool_messages = []
        tool_results = list(
            state["tool_results"]
        )

        for tool_call in state[
            "tool_calls"
        ]:
            function = tool_call.get(
                "function",
                {},
            )

            tool_name = function.get(
                "name",
                "",
            )

            arguments = function.get(
                "arguments",
                {},
            )

            if isinstance(
                arguments,
                str,
            ):
                try:
                    arguments = (
                        json.loads(arguments)
                    )
                except json.JSONDecodeError:
                    arguments = {}

            result = (
                await execute_business_tool(
                    tool_name=tool_name,
                    arguments=arguments,
                    db=db,
                    context=context,
                )
            )

            tool_results.append(
                {
                    "tool": tool_name,
                    "arguments": arguments,
                    "result": result,
                }
            )

            tool_messages.append(
                {
                    "role": "tool",
                    "content": json.dumps(
                        result,
                        default=str,
                    ),
                }
            )

        return {
            "messages": (
                state["messages"]
                + tool_messages
            ),
            "tool_results": tool_results,
            "tool_calls": [],
        }

    def after_model(
        state: BusinessAgentState,
    ) -> str:
        if (
            state["iterations"]
            >= MAX_AGENT_ITERATIONS
        ):
            return "end"

        if state["tool_calls"]:
            return "tools"

        return "end"

    graph = StateGraph(
        BusinessAgentState
    )

    graph.add_node(
        "model",
        model_node,
    )

    graph.add_node(
        "tools",
        tool_node,
    )

    graph.set_entry_point(
        "model"
    )

    graph.add_conditional_edges(
        "model",
        after_model,
        {
            "tools": "tools",
            "end": END,
        },
    )

    graph.add_edge(
        "tools",
        "model",
    )

    return graph.compile()
