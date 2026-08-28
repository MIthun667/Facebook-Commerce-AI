"use client";

import {
  ArrowUp,
  ImagePlus,
  Paperclip,
} from "lucide-react";

export function ChatComposer() {
  return (
    <div className="border-t border-zinc-200 bg-white px-6 py-4">
      <div className="mx-auto max-w-3xl">
        <div className="rounded-2xl border border-zinc-300 bg-white p-3 shadow-sm">
          <textarea
            placeholder="Ask anything about your business..."
            rows={2}
            className="w-full resize-none border-0 bg-transparent px-2 py-1 text-sm text-zinc-900 outline-none placeholder:text-zinc-400"
          />

          <div className="mt-2 flex items-center justify-between">
            <div className="flex items-center gap-1">
              <button className="rounded-lg p-2 text-zinc-500 hover:bg-zinc-100">
                <Paperclip size={18} />
              </button>

              <button className="rounded-lg p-2 text-zinc-500 hover:bg-zinc-100">
                <ImagePlus size={18} />
              </button>
            </div>

            <button className="flex h-9 w-9 items-center justify-center rounded-xl bg-zinc-950 text-white hover:bg-zinc-800">
              <ArrowUp size={17} />
            </button>
          </div>
        </div>

        <p className="mt-2 text-center text-[11px] text-zinc-400">
          AI actions requiring approval will always ask
          before changing business data.
        </p>
      </div>
    </div>
  );
}
