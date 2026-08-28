from datetime import datetime, timedelta, timezone

from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import (
    create_access_token,
    hash_password,
    verify_password,
)
from app.core.slug import slugify
from app.models.enums import (
    MembershipRole,
    MembershipStatus,
    SubscriptionStatus,
    TenantStatus,
    UserStatus,
)
from app.models.subscription import Subscription
from app.models.subscription_plan import SubscriptionPlan
from app.models.tenant import Tenant
from app.models.tenant_membership import TenantMembership
from app.models.user import User
from app.schemas.auth import (
    AuthResponse,
    LoginRequest,
    RegisterRequest,
)


async def register_user(
    db: AsyncSession,
    payload: RegisterRequest,
) -> AuthResponse:
    email = payload.email.lower()

    result = await db.execute(
        select(User).where(User.email == email)
    )

    if result.scalar_one_or_none():
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="An account with this email already exists.",
        )

    plan_result = await db.execute(
        select(SubscriptionPlan).where(
            SubscriptionPlan.code == "starter",
            SubscriptionPlan.is_active.is_(True),
        )
    )

    starter_plan = plan_result.scalar_one_or_none()

    if starter_plan is None:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Starter subscription plan is not configured.",
        )

    user = User(
        email=email,
        password_hash=hash_password(payload.password),
        full_name=payload.full_name.strip(),
        status=UserStatus.ACTIVE,
        email_verified=False,
    )

    tenant = Tenant(
        name=payload.business_name.strip(),
        slug=slugify(payload.business_name),
        status=TenantStatus.TRIAL,
    )

    db.add_all([user, tenant])

    await db.flush()

    membership = TenantMembership(
        tenant_id=tenant.id,
        user_id=user.id,
        role=MembershipRole.OWNER,
        status=MembershipStatus.ACTIVE,
    )

    now = datetime.now(timezone.utc)

    subscription = Subscription(
        tenant_id=tenant.id,
        plan_id=starter_plan.id,
        status=SubscriptionStatus.TRIALING,
        trial_ends_at=now + timedelta(days=14),
        current_period_start=now,
        current_period_end=now + timedelta(days=14),
    )

    db.add_all([
        membership,
        subscription,
    ])

    await db.commit()

    await db.refresh(user)
    await db.refresh(tenant)

    access_token = create_access_token(
        user_id=user.id,
        tenant_id=tenant.id,
        role=membership.role.value,
    )

    return AuthResponse(
        access_token=access_token,
        user=user,
        tenant=tenant,
        role=membership.role.value,
    )


async def login_user(
    db: AsyncSession,
    payload: LoginRequest,
) -> AuthResponse:
    email = payload.email.lower()

    result = await db.execute(
        select(User).where(User.email == email)
    )

    user = result.scalar_one_or_none()

    if user is None or not verify_password(
        payload.password,
        user.password_hash,
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password.",
        )

    membership_result = await db.execute(
        select(TenantMembership).where(
            TenantMembership.user_id == user.id,
            TenantMembership.status == MembershipStatus.ACTIVE,
        )
    )

    membership = membership_result.scalars().first()

    if membership is None:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="No active business membership found.",
        )

    tenant_result = await db.execute(
        select(Tenant).where(
            Tenant.id == membership.tenant_id
        )
    )

    tenant = tenant_result.scalar_one()

    access_token = create_access_token(
        user_id=user.id,
        tenant_id=tenant.id,
        role=membership.role.value,
    )

    return AuthResponse(
        access_token=access_token,
        user=user,
        tenant=tenant,
        role=membership.role.value,
    )
