import { Boxes } from "lucide-react";

import type { ToolResult } from "@/types/ai";

interface InventoryItem {
  product?: string;
  variant?: string;
  sku?: string;
  color?: string | null;
  size?: string | null;
  stock?: number;
}

interface InventoryCardProps {
  toolResult: ToolResult;
}

export function InventoryCard({
  toolResult,
}: InventoryCardProps) {
  const result = toolResult.result as {
    found?: boolean;
    inventory?: InventoryItem[];
  };

  const inventory =
    result.inventory ?? [];

  if (!result.found || inventory.length === 0) {
    return null;
  }

  return (
    <div className="mt-3 overflow-hidden rounded-xl border border-zinc-200 bg-white">
      <div className="flex items-center gap-2 border-b border-zinc-200 px-4 py-3">
        <Boxes
          size={16}
          className="text-zinc-500"
        />

        <div>
          <p className="text-sm font-medium text-zinc-900">
            Inventory
          </p>

          <p className="text-xs text-zinc-500">
            Live business data
          </p>
        </div>
      </div>

      <div className="divide-y divide-zinc-100">
        {inventory.map(
          (item, index) => (
            <div
              key={
                item.sku ??
                `${item.product}-${index}`
              }
              className="flex items-center justify-between gap-4 px-4 py-3"
            >
              <div className="min-w-0">
                <p className="truncate text-sm font-medium text-zinc-900">
                  {item.product}
                </p>

                <p className="mt-0.5 text-xs text-zinc-500">
                  {item.variant}
                  {item.sku
                    ? ` · ${item.sku}`
                    : ""}
                </p>
              </div>

              <div className="text-right">
                <p className="text-lg font-semibold text-zinc-950">
                  {item.stock ?? 0}
                </p>

                <p className="text-[11px] text-zinc-400">
                  in stock
                </p>
              </div>
            </div>
          ),
        )}
      </div>
    </div>
  );
}
