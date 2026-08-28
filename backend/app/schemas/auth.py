from uuid import UUID

from pydantic import BaseModel, EmailStr, Field


class RegisterRequest(BaseModel):
    email: EmailStr

    password: str = Field(
        min_length=8,
        max_length=128,
    )

    full_name: str = Field(
        min_length=2,
        max_length=255,
    )

    business_name: str = Field(
        min_length=2,
        max_length=255,
    )


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: UUID
    email: EmailStr
    full_name: str | None
    email_verified: bool

    model_config = {
        "from_attributes": True,
    }


class TenantResponse(BaseModel):
    id: UUID
    name: str
    slug: str
    status: str

    model_config = {
        "from_attributes": True,
    }


class AuthResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"

    user: UserResponse
    tenant: TenantResponse

    role: str


class CurrentContextResponse(BaseModel):
    user: UserResponse
    tenant: TenantResponse
    role: str
