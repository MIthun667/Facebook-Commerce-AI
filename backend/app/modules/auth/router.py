from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.modules.auth.dependencies import (
    CurrentTenantContext,
    get_current_context,
)
from app.modules.auth.service import (
    login_user,
    register_user,
)
from app.schemas.auth import (
    AuthResponse,
    CurrentContextResponse,
    LoginRequest,
    RegisterRequest,
)


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)


@router.post(
    "/register",
    response_model=AuthResponse,
    status_code=201,
)
async def register(
    payload: RegisterRequest,
    db: AsyncSession = Depends(get_db),
):
    return await register_user(
        db,
        payload,
    )


@router.post(
    "/login",
    response_model=AuthResponse,
)
async def login(
    payload: LoginRequest,
    db: AsyncSession = Depends(get_db),
):
    return await login_user(
        db,
        payload,
    )


@router.get(
    "/me",
    response_model=CurrentContextResponse,
)
async def me(
    context: CurrentTenantContext = Depends(
        get_current_context
    ),
):
    return CurrentContextResponse(
        user=context.user,
        tenant=context.tenant,
        role=context.role,
    )
