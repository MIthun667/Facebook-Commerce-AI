import { BusinessPulseCard } from "./business-pulse-card";
import { ChatComposer } from "./chat-composer";

interface BusinessChatProps {
  businessName: string;
}

export function BusinessChat({
  businessName,
}: BusinessChatProps) {
  return (
    <main className="flex min-w-0 flex-1 flex-col bg-[#fafafa]">
      <header className="flex h-16 items-center justify-between border-b border-zinc-200 bg-white px-6">
        <div>
          <h1 className="text-sm font-semibold text-zinc-950">
            Business AI
          </h1>

          <p className="text-xs text-zinc-500">
            {businessName}
          </p>
        </div>

        <div className="flex items-center gap-2 rounded-full border border-zinc-200 px-3 py-1.5 text-xs text-zinc-600">
          <span className="h-2 w-2 rounded-full bg-emerald-500" />
          AI ready
        </div>
      </header>

      <div className="flex-1 overflow-y-auto px-6 py-8">
        <div className="mx-auto max-w-3xl">
          <div className="mb-8">
            <p className="text-sm text-zinc-500">
              Business AI
            </p>

            <h2 className="mt-2 text-2xl font-semibold tracking-tight text-zinc-950">
              What do you want to work on?
            </h2>

            <p className="mt-2 max-w-xl text-sm leading-6 text-zinc-600">
              Ask about products, inventory, customers,
              orders, campaigns, or business performance.
            </p>
          </div>

          <BusinessPulseCard />
        </div>
      </div>

      <ChatComposer />
    </main>
  );
}
