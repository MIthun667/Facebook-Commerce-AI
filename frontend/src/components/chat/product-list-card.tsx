import { Package } from "lucide-react";

import type { ToolResult } from "@/types/ai";

interface ProductItem {
  id?: string;
  name?: string;
  base_price?: string;
  currency?: string;
  status?: string;
  ai_sellable?: boolean;
}

interface ProductListCardProps {
  toolResult: ToolResult;
}

export function ProductListCard({
  toolResult,
}: ProductListCardProps) {
  const result = toolResult.result as {
    count?: number;
    products?: ProductItem[];
  };

  const products = result.products ?? [];

  if (products.length === 0) {
    return null;
  }

  return (
    <div className="mt-3 overflow-hidden rounded-xl border border-zinc-200 bg-white">
      <div className="flex items-center justify-between border-b border-zinc-200 px-4 py-3">
        <div className="flex items-center gap-2">
          <Package
            size={16}
            className="text-zinc-500"
          />

          <div>
            <p className="text-sm font-medium text-zinc-900">
              Products
            </p>

            <p className="text-xs text-zinc-500">
              {result.count ?? products.length}{" "}
              product
              {(result.count ?? products.length) ===
              1
                ? ""
                : "s"}
            </p>
          </div>
        </div>
      </div>

      <div className="divide-y divide-zinc-100">
        {products.map(
          (product, index) => (
            <div
              key={
                product.id ??
                `${product.name}-${index}`
              }
              className="flex items-center justify-between gap-4 px-4 py-3"
            >
              <div className="min-w-0">
                <p className="truncate text-sm font-medium text-zinc-900">
                  {product.name}
                </p>

                <p className="mt-0.5 text-xs capitalize text-zinc-500">
                  {product.status}
                  {product.ai_sellable
                    ? " · AI selling"
                    : ""}
                </p>
              </div>

              <p className="whitespace-nowrap text-sm font-semibold text-zinc-950">
                {product.currency}{" "}
                {Number(
                  product.base_price ?? 0,
                ).toLocaleString()}
              </p>
            </div>
          ),
        )}
      </div>
    </div>
  );
}
