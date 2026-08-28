export interface User {
  id: string;
  email: string;
  full_name: string | null;
  email_verified: boolean;
}

export interface Tenant {
  id: string;
  name: string;
  slug: string;
  status: string;
}

export interface AuthContext {
  user: User;
  tenant: Tenant;
  role: string;
}

export interface ProductListItem {
  id: string;
  name: string;
  slug: string;
  base_price: number;
  currency: string;
  status: string;
  ai_sellable: boolean;
}

export interface ProductVariant {
  id: string;
  sku: string;
  title: string;
  color: string | null;
  size: string | null;
  price_override: string | null;
  is_active: boolean;
  stock: number;
}

export interface ProductDetail {
  id: string;
  name: string;
  slug: string;
  description: string | null;
  base_price: string;
  compare_at_price: string | null;
  cost_price: string | null;
  currency: string;
  status: string;
  ai_sellable: boolean;
  ai_recommendable: boolean;
  category_id: string | null;
  variants: ProductVariant[];
}
