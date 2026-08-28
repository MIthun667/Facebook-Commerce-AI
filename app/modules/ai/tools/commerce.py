import re
from typing import Any

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.inventory_movement import InventoryMovement
from app.models.product import Product
from app.models.product_variant import ProductVariant
from app.modules.auth.dependencies import CurrentTenantContext


def normalize_text(value: str | None) -> str:
    if not value:
        return ""

    return re.sub(
        r"[^a-z0-9]+",
        " ",
        value.lower(),
    ).strip()


def query_tokens(query: str) -> list[str]:
    tokens = normalize_text(
        query
    ).split()

    ignored = {
        "a",
        "an",
        "the",
        "do",
        "does",
        "i",
        "my",
        "have",
        "currently",
        "current",
        "how",
        "many",
        "inventory",
        "stock",
        "of",
        "in",
    }

    return [
        token
        for token in tokens
        if token not in ignored
    ]


async def list_products_tool(
    db: AsyncSession,
    context: CurrentTenantContext,
) -> dict[str, Any]:
    result = await db.execute(
        select(Product)
        .where(
            Product.tenant_id
            == context.tenant_id
        )
        .order_by(
            Product.created_at.desc()
        )
    )

    products = list(
        result.scalars().all()
    )

    return {
        "count": len(products),
        "products": [
            {
                "id": str(product.id),
                "name": product.name,
                "base_price": str(
                    product.base_price
                ),
                "currency": product.currency,
                "status": (
                    product.status.value
                ),
                "ai_sellable": (
                    product.ai_sellable
                ),
            }
            for product in products
        ],
    }


async def _load_catalog_variants(
    db: AsyncSession,
    context: CurrentTenantContext,
):
    result = await db.execute(
        select(
            Product,
            ProductVariant,
        )
        .join(
            ProductVariant,
            ProductVariant.product_id
            == Product.id,
        )
        .where(
            Product.tenant_id
            == context.tenant_id,
            ProductVariant.tenant_id
            == context.tenant_id,
        )
        .order_by(
            Product.name,
            ProductVariant.title,
        )
    )

    return result.all()


async def _find_matching_variants(
    db: AsyncSession,
    context: CurrentTenantContext,
    query: str,
):
    rows = await _load_catalog_variants(
        db,
        context,
    )

    tokens = query_tokens(query)

    if not tokens:
        return rows

    scored = []

    for product, variant in rows:
        haystack = normalize_text(
            " ".join(
                [
                    product.name,
                    variant.title,
                    variant.sku,
                    variant.color or "",
                    variant.size or "",
                ]
            )
        )

        score = sum(
            1
            for token in tokens
            if token in haystack
        )

        if score > 0:
            scored.append(
                (
                    score,
                    product,
                    variant,
                )
            )

    if not scored:
        return []

    best_score = max(
        score
        for score, _, _ in scored
    )

    return [
        (
            product,
            variant,
        )
        for score, product, variant in scored
        if score == best_score
    ]


async def _get_stock(
    db: AsyncSession,
    context: CurrentTenantContext,
    variant_id,
) -> int:
    result = await db.execute(
        select(
            func.coalesce(
                func.sum(
                    InventoryMovement.quantity
                ),
                0,
            )
        )
        .where(
            InventoryMovement.tenant_id
            == context.tenant_id,
            InventoryMovement.variant_id
            == variant_id,
        )
    )

    return int(
        result.scalar_one()
    )


async def get_product_tool(
    db: AsyncSession,
    context: CurrentTenantContext,
    query: str,
) -> dict[str, Any]:
    rows = await _find_matching_variants(
        db,
        context,
        query,
    )

    if not rows:
        return {
            "found": False,
            "message": (
                "No matching product found."
            ),
        }

    product = rows[0][0]

    variants = []

    for _, variant in rows:
        stock = await _get_stock(
            db,
            context,
            variant.id,
        )

        variants.append(
            {
                "id": str(variant.id),
                "sku": variant.sku,
                "title": variant.title,
                "color": variant.color,
                "size": variant.size,
                "stock": stock,
            }
        )

    return {
        "found": True,
        "product": {
            "id": str(product.id),
            "name": product.name,
            "description": (
                product.description
            ),
            "base_price": str(
                product.base_price
            ),
            "currency": product.currency,
            "status": (
                product.status.value
            ),
            "ai_sellable": (
                product.ai_sellable
            ),
        },
        "variants": variants,
    }


async def get_inventory_tool(
    db: AsyncSession,
    context: CurrentTenantContext,
    query: str,
) -> dict[str, Any]:
    rows = await _find_matching_variants(
        db,
        context,
        query,
    )

    if not rows:
        return {
            "found": False,
            "message": (
                "No matching inventory "
                "variant found."
            ),
        }

    inventory = []

    for product, variant in rows:
        stock = await _get_stock(
            db,
            context,
            variant.id,
        )

        inventory.append(
            {
                "product": product.name,
                "variant": variant.title,
                "sku": variant.sku,
                "color": variant.color,
                "size": variant.size,
                "stock": stock,
            }
        )

    return {
        "found": True,
        "inventory": inventory,
    }
