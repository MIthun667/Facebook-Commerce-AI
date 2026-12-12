import type { BusinessAIResponse } from "@/types/ai";
import type {
  AuthContext,
  ProductDetail,
  ProductListItem,
} from "@/types/commerce";

const API_URL =
  process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";

async function apiRequest<T>(
  path: string,
  token: string,
): Promise<T> {
  const response = await fetch(`${API_URL}${path}`, {
    headers: {
      Authorization: `Bearer ${token}`,
      "Content-Type": "application/json",
    },
    cache: "no-store",
  });

  if (!response.ok) {
    const body = await response.json().catch(() => null);

    throw new Error(
      body?.detail ??
        `Request failed with status ${response.status}`,
    );
  }

  return response.json() as Promise<T>;
}

export function getAuthContext(token: string) {
  return apiRequest<AuthContext>("/auth/me", token);
}

export function getProducts(token: string) {
  return apiRequest<ProductListItem[]>(
    "/commerce/products",
    token,
  );
}

export function getProduct(
  token: string,
  productId: string,
) {
  return apiRequest<ProductDetail>(
    `/commerce/products/${productId}`,
    token,
  );
}



export async function sendBusinessMessage(
  token: string,
  message: string,
): Promise<BusinessAIResponse> {
  const response = await fetch(
    `${API_URL}/ai/chat`,
    {
      method: "POST",
      headers: {
        Authorization: `Bearer ${token}`,
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        message,
      }),
    },
  );

  if (!response.ok) {
    const body = await response
      .json()
      .catch(() => null);

    throw new Error(
      body?.detail ??
        `AI request failed with status ${response.status}`,
    );
  }

  return response.json();
}
