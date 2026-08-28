from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.slug import slugify
from app.models.category import Category
from app.models.enums import (
    InventoryMovementType,
    ProductStatus,
)
from app.models.inventory_movement import InventoryMovement
from app.models.product import Product
from app.models.product_variant import ProductVariant
from app.modules.auth.dependencies import CurrentTenantContext
from app.schemas.catalog import (
    CategoryCreate,
    ProductCreate,
)


async def create_category(
    db: AsyncSession,
    context: CurrentTenantContext,
    payload: CategoryCreate,
) -> Category:
    category = Category(
        tenant_id=context.tenant_id,
        name=payload.name.strip(),
        slug=slugify(payload.name),
        parent_id=payload.parent_id,
    )

    db.add(category)

    await db.commit()
    await db.refresh(category)

    return category


async def list_categories(
    db: AsyncSession,
    context: CurrentTenantContext,
) -> list[Category]:
    result = await db.execute(
        select(Category)
        .where(
            Category.tenant_id
            == context.tenant_id
        )
        .order_by(Category.name)
    )

    return list(result.scalars().all())


async def create_product(
    db: AsyncSession,
    context: CurrentTenantContext,
    payload: ProductCreate,
) -> Product:
    product = Product(
        tenant_id=context.tenant_id,
        category_id=payload.category_id,
        name=payload.name.strip(),
        slug=slugify(payload.name),
        description=payload.description,
        base_price=payload.base_price,
        compare_at_price=payload.compare_at_price,
        cost_price=payload.cost_price,
        currency=payload.currency.upper(),
        status=ProductStatus.ACTIVE,
        ai_sellable=payload.ai_sellable,
        ai_recommendable=payload.ai_recommendable,
    )

    db.add(product)
    await db.flush()

    for variant_payload in payload.variants:
        variant = ProductVariant(
            tenant_id=context.tenant_id,
            product_id=product.id,
            sku=variant_payload.sku.strip(),
            title=variant_payload.title.strip(),
            color=variant_payload.color,
            size=variant_payload.size,
            price_override=variant_payload.price_override,
            is_active=True,
        )

        db.add(variant)
        await db.flush()

        if variant_payload.initial_stock > 0:
            movement = InventoryMovement(
                tenant_id=context.tenant_id,
                variant_id=variant.id,
                movement_type=InventoryMovementType.RESTOCK,
                quantity=variant_payload.initial_stock,
                reference_type="initial_stock",
                reference_id=str(product.id),
                note="Initial inventory",
            )

            db.add(movement)

    await db.commit()
    await db.refresh(product)

    return product


async def list_products(
    db: AsyncSession,
    context: CurrentTenantContext,
) -> list[Product]:
    result = await db.execute(
        select(Product)
        .where(
            Product.tenant_id
            == context.tenant_id
        )
        .order_by(Product.created_at.desc())
    )

    return list(result.scalars().all())


async def get_variant_stock(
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

    return int(result.scalar_one())


async def get_product_by_id(
    db: AsyncSession,
    context: CurrentTenantContext,
    product_id,
) -> Product | None:
    result = await db.execute(
        select(Product)
        .where(
            Product.id == product_id,
            Product.tenant_id == context.tenant_id,
        )
    )

    return result.scalar_one_or_none()


async def get_product_detail(
    db: AsyncSession,
    context: CurrentTenantContext,
    product_id,
) -> dict | None:
    product = await get_product_by_id(
        db,
        context,
        product_id,
    )

    if product is None:
        return None

    variant_result = await db.execute(
        select(ProductVariant)
        .where(
            ProductVariant.product_id == product.id,
            ProductVariant.tenant_id
            == context.tenant_id,
        )
        .order_by(ProductVariant.title)
    )

    variants = list(
        variant_result.scalars().all()
    )

    variant_data = []

    for variant in variants:
        stock = await get_variant_stock(
            db,
            context,
            variant.id,
        )

        variant_data.append(
            {
                "id": variant.id,
                "sku": variant.sku,
                "title": variant.title,
                "color": variant.color,
                "size": variant.size,
                "price_override": variant.price_override,
                "is_active": variant.is_active,
                "stock": stock,
            }
        )

    return {
        "id": product.id,
        "name": product.name,
        "slug": product.slug,
        "description": product.description,
        "base_price": product.base_price,
        "compare_at_price": product.compare_at_price,
        "cost_price": product.cost_price,
        "currency": product.currency,
        "status": product.status.value,
        "ai_sellable": product.ai_sellable,
        "ai_recommendable": product.ai_recommendable,
        "category_id": product.category_id,
        "variants": variant_data,
    }


async def update_product(
    db: AsyncSession,
    context: CurrentTenantContext,
    product_id,
    payload,
) -> Product | None:
    product = await get_product_by_id(
        db,
        context,
        product_id,
    )

    if product is None:
        return None

    update_data = payload.model_dump(
        exclude_unset=True
    )

    if "name" in update_data:
        product.name = update_data["name"].strip()
        product.slug = slugify(
            update_data["name"]
        )

    for field in (
        "category_id",
        "description",
        "base_price",
        "compare_at_price",
        "cost_price",
        "ai_sellable",
        "ai_recommendable",
    ):
        if field in update_data:
            setattr(
                product,
                field,
                update_data[field],
            )

    await db.commit()
    await db.refresh(product)

    return product


async def archive_product(
    db: AsyncSession,
    context: CurrentTenantContext,
    product_id,
) -> Product | None:
    product = await get_product_by_id(
        db,
        context,
        product_id,
    )

    if product is None:
        return None

    product.status = ProductStatus.ARCHIVED
    product.ai_sellable = False
    product.ai_recommendable = False

    await db.commit()
    await db.refresh(product)

    return product


async def adjust_inventory(
    db: AsyncSession,
    context: CurrentTenantContext,
    variant_id,
    quantity: int,
    note: str | None = None,
) -> int | None:
    result = await db.execute(
        select(ProductVariant)
        .where(
            ProductVariant.id == variant_id,
            ProductVariant.tenant_id
            == context.tenant_id,
        )
    )

    variant = result.scalar_one_or_none()

    if variant is None:
        return None

    movement = InventoryMovement(
        tenant_id=context.tenant_id,
        variant_id=variant.id,
        movement_type=InventoryMovementType.ADJUSTMENT,
        quantity=quantity,
        reference_type="manual_adjustment",
        note=note,
    )

    db.add(movement)

    await db.commit()

    return await get_variant_stock(
        db,
        context,
        variant.id,
    )
