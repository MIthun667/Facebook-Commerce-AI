import {
  ArrowUpRight,
  PackageCheck,
  Sparkles,
} from "lucide-react";

export function BusinessPulseCard() {
  return (
    <div className="max-w-2xl rounded-2xl border border-zinc-200 bg-white p-5 shadow-sm">
      <div className="mb-4 flex items-center gap-2">
        <div className="flex h-8 w-8 items-center justify-center rounded-lg bg-zinc-100">
          <Sparkles size={16} />
        </div>

        <div>
          <p className="text-sm font-semibold text-zinc-950">
            Business Pulse
          </p>

          <p className="text-xs text-zinc-500">
            Live business intelligence
          </p>
        </div>
      </div>

      <div className="flex items-start gap-3">
        <PackageCheck
          className="mt-0.5 text-zinc-500"
          size={18}
        />

        <div className="flex-1">
          <p className="text-sm font-medium text-zinc-900">
            Your catalog is ready for AI selling.
          </p>

          <p className="mt-1 text-sm leading-6 text-zinc-600">
            Your active product has live variant-level
            inventory and can now be exposed to future
            sales agents.
          </p>

          <button className="mt-3 flex items-center gap-1 text-sm font-medium text-zinc-900">
            View product
            <ArrowUpRight size={14} />
          </button>
        </div>
      </div>
    </div>
  );
}
