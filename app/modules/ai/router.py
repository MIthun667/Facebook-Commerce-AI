from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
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
    db: AsyncSession = Depends(get_db),
    context: CurrentTenantContext = Depends(
        get_current_context
    ),
):
    return await business_chat(
        db=db,
        context=context,
        message=payload.message,
    )
