import type { ProductDetail } from "@/types/commerce";

interface ContextPanelProps {
  businessName: string;
  product: ProductDetail | null;
}

export function ContextPanel({
  businessName,
  product,
}: ContextPanelProps) {
  return (
    <aside className="hidden h-screen w-[310px] shrink-0 border-l border-zinc-200 bg-white xl:block">
      <div className="flex h-16 items-center border-b border-zinc-200 px-5">
        <div>
          <p className="text-xs text-zinc-500">
            Workspace
          </p>

          <p className="text-sm font-semibold text-zinc-950">
            {businessName}
          </p>
        </div>
      </div>

      <div className="p-5">
        <p className="text-xs font-medium uppercase tracking-wider text-zinc-400">
          Active context
        </p>

        {product ? (
          <div className="mt-4">
            <p className="text-sm font-semibold text-zinc-950">
              {product.name}
            </p>

            <p className="mt-1 text-sm text-zinc-500">
              {product.currency} {product.base_price}
            </p>

            <div className="mt-5">
              <p className="text-xs font-medium text-zinc-500">
                Inventory
              </p>

              <div className="mt-2 space-y-2">
                {product.variants.map((variant) => (
                  <div
                    key={variant.id}
                    className="flex items-center justify-between rounded-lg border border-zinc-200 px-3 py-2"
                  >
                    <div>
                      <p className="text-xs font-medium text-zinc-800">
                        {variant.title}
                      </p>

                      <p className="text-[11px] text-zinc-400">
                        {variant.sku}
                      </p>
                    </div>

                    <span className="text-xs font-semibold text-zinc-900">
                      {variant.stock}
                    </span>
                  </div>
                ))}
              </div>
            </div>

            <div className="mt-5 border-t border-zinc-200 pt-4">
              <div className="flex items-center justify-between text-xs">
                <span className="text-zinc-500">
                  AI selling
                </span>

                <span className="font-medium text-zinc-900">
                  {product.ai_sellable
                    ? "Enabled"
                    : "Disabled"}
                </span>
              </div>
            </div>
          </div>
        ) : (
          <p className="mt-4 text-sm text-zinc-500">
            No business object selected.
          </p>
        )}
      </div>
    </aside>
  );
}
