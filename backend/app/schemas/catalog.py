from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel, Field


class CategoryCreate(BaseModel):
    name: str = Field(
        min_length=1,
        max_length=150,
    )

    parent_id: UUID | None = None


class CategoryResponse(BaseModel):
    id: UUID
    name: str
    slug: str
    parent_id: UUID | None

    model_config = {
        "from_attributes": True,
    }


class VariantCreate(BaseModel):
    sku: str = Field(
        min_length=1,
        max_length=100,
    )

    title: str = Field(
        min_length=1,
        max_length=255,
    )

    color: str | None = None
    size: str | None = None

    price_override: Decimal | None = Field(
        default=None,
        ge=0,
    )

    initial_stock: int = Field(
        default=0,
        ge=0,
    )


class ProductCreate(BaseModel):
    name: str = Field(
        min_length=1,
        max_length=255,
    )

    category_id: UUID | None = None

    description: str | None = None

    base_price: Decimal = Field(
        ge=0,
    )

    compare_at_price: Decimal | None = Field(
        default=None,
        ge=0,
    )

    cost_price: Decimal | None = Field(
        default=None,
        ge=0,
    )

    currency: str = Field(
        default="BDT",
        min_length=3,
        max_length=3,
    )

    ai_sellable: bool = True
    ai_recommendable: bool = True

    variants: list[VariantCreate] = Field(default_factory=list)


class VariantResponse(BaseModel):
    id: UUID
    sku: str
    title: str
    color: str | None
    size: str | None
    price_override: Decimal | None
    is_active: bool
    stock: int = 0


class ProductResponse(BaseModel):
    id: UUID
    name: str
    slug: str
    description: str | None
    base_price: Decimal
    compare_at_price: Decimal | None
    cost_price: Decimal | None
    currency: str
    status: str
    ai_sellable: bool
    ai_recommendable: bool
    category_id: UUID | None

    variants: list[VariantResponse] = Field(default_factory=list)


class ProductUpdate(BaseModel):
    name: str | None = Field(
        default=None,
        min_length=1,
        max_length=255,
    )

    category_id: UUID | None = None

    description: str | None = None

    base_price: Decimal | None = Field(
        default=None,
        ge=0,
    )

    compare_at_price: Decimal | None = Field(
        default=None,
        ge=0,
    )

    cost_price: Decimal | None = Field(
        default=None,
        ge=0,
    )

    ai_sellable: bool | None = None
    ai_recommendable: bool | None = None


class InventoryAdjustmentRequest(BaseModel):
    quantity: int

    note: str | None = Field(
        default=None,
        max_length=500,
    )


class InventoryAdjustmentResponse(BaseModel):
    variant_id: UUID
    movement_quantity: int
    stock: int


class ProductDetailResponse(BaseModel):
    id: UUID
    name: str
    slug: str
    description: str | None
    base_price: Decimal
    compare_at_price: Decimal | None
    cost_price: Decimal | None
    currency: str
    status: str
    ai_sellable: bool
    ai_recommendable: bool
    category_id: UUID | None

    variants: list[VariantResponse] = Field(
        default_factory=list
    )
