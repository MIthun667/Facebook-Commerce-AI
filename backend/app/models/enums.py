from enum import Enum


class UserStatus(str, Enum):
    ACTIVE = "active"
    INVITED = "invited"
    SUSPENDED = "suspended"


class TenantStatus(str, Enum):
    ACTIVE = "active"
    TRIAL = "trial"
    SUSPENDED = "suspended"
    CANCELLED = "cancelled"


class MembershipRole(str, Enum):
    OWNER = "owner"
    ADMIN = "admin"
    SUPERVISOR = "supervisor"
    SALES_AGENT = "sales_agent"
    SUPPORT_AGENT = "support_agent"
    MARKETING_AGENT = "marketing_agent"
    ANALYST = "analyst"


class MembershipStatus(str, Enum):
    ACTIVE = "active"
    INVITED = "invited"
    SUSPENDED = "suspended"


class SubscriptionStatus(str, Enum):
    TRIALING = "trialing"
    ACTIVE = "active"
    PAST_DUE = "past_due"
    CANCELLED = "cancelled"
    EXPIRED = "expired"
