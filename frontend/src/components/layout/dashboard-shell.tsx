"use client";

import { useEffect, useRef, useState } from "react";

import { BusinessChat } from "@/components/chat/business-chat";
import { ContextPanel } from "@/components/context/context-panel";
import { Sidebar } from "@/components/navigation/sidebar";
import {
  getAuthContext,
  getProduct,
  getProducts,
} from "@/lib/api";
import type {
  AuthContext,
  ProductDetail,
} from "@/types/commerce";

const API_URL =
  process.env.NEXT_PUBLIC_API_URL ??
  "http://localhost:8000";

export function DashboardShell() {
  const initialized = useRef(false);

  const [auth, setAuth] =
    useState<AuthContext | null>(null);

  const [product, setProduct] =
    useState<ProductDetail | null>(null);

  const [loading, setLoading] = useState(true);

  const [error, setError] =
    useState<string | null>(null);

  useEffect(() => {
    if (initialized.current) {
      return;
    }

    initialized.current = true;

    async function bootstrap() {
      try {
        const loginResponse = await fetch(
          `${API_URL}/auth/login`,
          {
            method: "POST",
            headers: {
              "Content-Type": "application/json",
            },
            body: JSON.stringify({
              email: "owner@example.com",
              password: "StrongTestPassword123!",
            }),
          },
        );

        if (!loginResponse.ok) {
          throw new Error(
            "Development login failed.",
          );
        }

        const loginData =
          await loginResponse.json();

        const token = loginData.access_token;

        localStorage.setItem(
          "facebook-commerce-ai-token",
          token,
        );

        const context =
          await getAuthContext(token);

        setAuth(context);

        const products =
          await getProducts(token);

        if (products.length > 0) {
          const detail = await getProduct(
            token,
            products[0].id,
          );

          setProduct(detail);
        }
      } catch (err) {
        setError(
          err instanceof Error
            ? err.message
            : "Unable to load workspace.",
        );
      } finally {
        setLoading(false);
      }
    }

    bootstrap();
  }, []);

  if (loading) {
    return (
      <div className="flex min-h-screen items-center justify-center bg-zinc-50 text-sm text-zinc-500">
        Loading workspace...
      </div>
    );
  }

  if (error || !auth) {
    return (
      <div className="flex min-h-screen items-center justify-center bg-zinc-50">
        <div className="rounded-xl border border-zinc-200 bg-white p-6">
          <p className="text-sm font-medium text-zinc-900">
            Unable to load workspace
          </p>

          <p className="mt-2 text-sm text-zinc-500">
            {error ??
              "Authentication context unavailable."}
          </p>
        </div>
      </div>
    );
  }

  return (
    <div className="flex h-screen overflow-hidden bg-white">
      <Sidebar />

      <BusinessChat
        businessName={auth.tenant.name}
      />

      <ContextPanel
        businessName={auth.tenant.name}
        product={product}
      />
    </div>
  );
}