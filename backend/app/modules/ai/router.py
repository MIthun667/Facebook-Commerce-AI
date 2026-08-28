from fastapi import APIRouter, Depends

from app.modules.ai.service import business_chat
from app.modules.auth.dependencies import (
    CurrentTenantContext,
    get_current_context,
)
from app.schemas.ai import (
    BusinessChatRequest,
    BusinessChatResponse,
)


router = APIRouter(
    prefix="/ai",
    tags=["Business AI"],
)


@router.post(
    "/chat",
    response_model=BusinessChatResponse,
)
async def chat_endpoint(
    payload: BusinessChatRequest,
    context: CurrentTenantContext = Depends(
        get_current_context
    ),
):
    return await business_chat(
        context,
        payload.message,
    )
