from dataclasses import dataclass
from uuid import UUID

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import decode_access_token
from app.db.session import get_db
from app.models.enums import MembershipStatus, UserStatus
from app.models.tenant import Tenant
from app.models.tenant_membership import TenantMembership
from app.models.user import User


bearer_scheme = HTTPBearer(
    auto_error=False,
)


@dataclass
class CurrentTenantContext:
    user: User
    tenant: Tenant
    membership: TenantMembership

    @property
    def user_id(self) -> UUID:
        return self.user.id

    @property
    def tenant_id(self) -> UUID:
        return self.tenant.id

    @property
    def role(self) -> str:
        return self.membership.role.value


async def get_current_context(
    credentials: HTTPAuthorizationCredentials | None = Depends(
        bearer_scheme
    ),
    db: AsyncSession = Depends(get_db),
) -> CurrentTenantContext:
    if credentials is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authentication required.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    try:
        payload = decode_access_token(
            credentials.credentials
        )

        user_id = UUID(payload["sub"])
        tenant_id = UUID(payload["tenant_id"])

    except (
        ValueError,
        KeyError,
        TypeError,
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired access token.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    result = await db.execute(
        select(
            User,
            Tenant,
            TenantMembership,
        )
        .join(
            TenantMembership,
            TenantMembership.user_id == User.id,
        )
        .join(
            Tenant,
            Tenant.id == TenantMembership.tenant_id,
        )
        .where(
            User.id == user_id,
            Tenant.id == tenant_id,
            User.status == UserStatus.ACTIVE,
            TenantMembership.status
            == MembershipStatus.ACTIVE,
        )
    )

    row = result.one_or_none()

    if row is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Active business membership not found.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    user, tenant, membership = row

    return CurrentTenantContext(
        user=user,
        tenant=tenant,
        membership=membership,
    )


def require_roles(*allowed_roles: str):
    async def dependency(
        context: CurrentTenantContext = Depends(
            get_current_context
        ),
    ) -> CurrentTenantContext:
        if context.role not in allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You do not have permission to perform this action.",
            )

        return context

    return dependency
