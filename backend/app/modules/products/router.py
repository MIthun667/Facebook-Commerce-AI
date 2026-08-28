from uuid import UUID

from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status,
)
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.modules.auth.dependencies import (
    CurrentTenantContext,
    get_current_context,
    require_roles,
)
from app.modules.products.service import (
    adjust_inventory,
    archive_product,
    create_category,
    create_product,
    get_product_detail,
    list_categories,
    list_products,
    update_product,
)
from app.schemas.catalog import (
    CategoryCreate,
    CategoryResponse,
    InventoryAdjustmentRequest,
    InventoryAdjustmentResponse,
    ProductCreate,
    ProductDetailResponse,
    ProductUpdate,
)


router = APIRouter(
    prefix="/commerce",
    tags=["Commerce"],
)


@router.post(
    "/categories",
    response_model=CategoryResponse,
    status_code=201,
)
async def create_category_endpoint(
    payload: CategoryCreate,
    db: AsyncSession = Depends(get_db),
    context: CurrentTenantContext = Depends(
        require_roles(
            "owner",
            "admin",
        )
    ),
):
    return await create_category(
        db,
        context,
        payload,
    )


@router.get(
    "/categories",
    response_model=list[CategoryResponse],
)
async def list_categories_endpoint(
    db: AsyncSession = Depends(get_db),
    context: CurrentTenantContext = Depends(
        get_current_context
    ),
):
    return await list_categories(
        db,
        context,
    )


@router.post(
    "/products",
    status_code=201,
)
async def create_product_endpoint(
    payload: ProductCreate,
    db: AsyncSession = Depends(get_db),
    context: CurrentTenantContext = Depends(
        require_roles(
            "owner",
            "admin",
        )
    ),
):
    product = await create_product(
        db,
        context,
        payload,
    )

    return {
        "id": product.id,
        "name": product.name,
        "slug": product.slug,
        "status": product.status.value,
    }


@router.get(
    "/products",
)
async def list_products_endpoint(
    db: AsyncSession = Depends(get_db),
    context: CurrentTenantContext = Depends(
        get_current_context
    ),
):
    products = await list_products(
        db,
        context,
    )

    return [
        {
            "id": product.id,
            "name": product.name,
            "slug": product.slug,
            "base_price": product.base_price,
            "currency": product.currency,
            "status": product.status.value,
            "ai_sellable": product.ai_sellable,
        }
        for product in products
    ]


@router.get(
    "/products/{product_id}",
    response_model=ProductDetailResponse,
)
async def get_product_endpoint(
    product_id: UUID,
    db: AsyncSession = Depends(get_db),
    context: CurrentTenantContext = Depends(
        get_current_context
    ),
):
    product = await get_product_detail(
        db,
        context,
        product_id,
    )

    if product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found.",
        )

    return product


@router.patch(
    "/products/{product_id}",
)
async def update_product_endpoint(
    product_id: UUID,
    payload: ProductUpdate,
    db: AsyncSession = Depends(get_db),
    context: CurrentTenantContext = Depends(
        require_roles(
            "owner",
            "admin",
        )
    ),
):
    product = await update_product(
        db,
        context,
        product_id,
        payload,
    )

    if product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found.",
        )

    return {
        "id": product.id,
        "name": product.name,
        "base_price": product.base_price,
        "status": product.status.value,
        "ai_sellable": product.ai_sellable,
        "ai_recommendable": product.ai_recommendable,
    }


@router.post(
    "/products/{product_id}/archive",
)
async def archive_product_endpoint(
    product_id: UUID,
    db: AsyncSession = Depends(get_db),
    context: CurrentTenantContext = Depends(
        require_roles(
            "owner",
            "admin",
        )
    ),
):
    product = await archive_product(
        db,
        context,
        product_id,
    )

    if product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found.",
        )

    return {
        "id": product.id,
        "status": product.status.value,
        "ai_sellable": product.ai_sellable,
    }


@router.post(
    "/variants/{variant_id}/inventory",
    response_model=InventoryAdjustmentResponse,
)
async def adjust_inventory_endpoint(
    variant_id: UUID,
    payload: InventoryAdjustmentRequest,
    db: AsyncSession = Depends(get_db),
    context: CurrentTenantContext = Depends(
        require_roles(
            "owner",
            "admin",
            "supervisor",
        )
    ),
):
    stock = await adjust_inventory(
        db,
        context,
        variant_id,
        payload.quantity,
        payload.note,
    )

    if stock is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Variant not found.",
        )

    return InventoryAdjustmentResponse(
        variant_id=variant_id,
        movement_quantity=payload.quantity,
        stock=stock,
    )
