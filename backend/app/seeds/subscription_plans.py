import asyncio
from decimal import Decimal

from sqlalchemy import select

from app.db.session import AsyncSessionLocal
from app.models.subscription_plan import SubscriptionPlan


PLANS = [
    {
        "code": "starter",
        "name": "Starter",
        "description": "For small Facebook businesses getting started.",
        "monthly_price": Decimal("1490.00"),
        "currency": "BDT",
        "facebook_page_limit": 1,
        "team_member_limit": 2,
        "monthly_ai_conversation_limit": 1000,
    },
    {
        "code": "growth",
        "name": "Growth",
        "description": "For growing businesses automating sales and support.",
        "monthly_price": Decimal("3990.00"),
        "currency": "BDT",
        "facebook_page_limit": 3,
        "team_member_limit": 10,
        "monthly_ai_conversation_limit": 5000,
    },
    {
        "code": "ai_business",
        "name": "AI Business",
        "description": "For businesses operating with advanced AI automation.",
        "monthly_price": Decimal("7990.00"),
        "currency": "BDT",
        "facebook_page_limit": 10,
        "team_member_limit": 25,
        "monthly_ai_conversation_limit": 15000,
    },
]


async def seed():
    async with AsyncSessionLocal() as session:
        for plan_data in PLANS:
            result = await session.execute(
                select(SubscriptionPlan).where(
                    SubscriptionPlan.code == plan_data["code"]
                )
            )

            existing = result.scalar_one_or_none()

            if existing:
                print(f"Plan already exists: {existing.code}")
                continue

            plan = SubscriptionPlan(**plan_data)

            session.add(plan)

            print(f"Creating plan: {plan_data['code']}")

        await session.commit()


if __name__ == "__main__":
    asyncio.run(seed())
