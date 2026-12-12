"use client";

import {
  ArrowUp,
  ImagePlus,
  Loader2,
  Paperclip,
} from "lucide-react";
import {
  FormEvent,
  KeyboardEvent,
  useState,
} from "react";

interface ChatComposerProps {
  onSend: (message: string) => Promise<void>;
  disabled?: boolean;
}

export function ChatComposer({
  onSend,
  disabled = false,
}: ChatComposerProps) {
  const [value, setValue] = useState("");

  async function submit() {
    const message = value.trim();

    if (!message || disabled) {
      return;
    }

    setValue("");

    await onSend(message);
  }

  async function handleSubmit(
    event: FormEvent,
  ) {
    event.preventDefault();

    await submit();
  }

  function handleKeyDown(
    event: KeyboardEvent<HTMLTextAreaElement>,
  ) {
    if (
      event.key === "Enter" &&
      !event.shiftKey
    ) {
      event.preventDefault();

      void submit();
    }
  }

  return (
    <div className="border-t border-zinc-200 bg-white px-6 py-4">
      <form
        onSubmit={handleSubmit}
        className="mx-auto max-w-3xl"
      >
        <div className="rounded-2xl border border-zinc-300 bg-white p-3 shadow-sm focus-within:border-zinc-400">
          <textarea
            value={value}
            onChange={(event) =>
              setValue(event.target.value)
            }
            onKeyDown={handleKeyDown}
            placeholder="Ask anything about your business..."
            rows={2}
            disabled={disabled}
            className="w-full resize-none border-0 bg-transparent px-2 py-1 text-sm text-zinc-900 outline-none placeholder:text-zinc-400 disabled:opacity-60"
          />

          <div className="mt-2 flex items-center justify-between">
            <div className="flex items-center gap-1">
              <button
                type="button"
                className="rounded-lg p-2 text-zinc-500 hover:bg-zinc-100"
              >
                <Paperclip size={18} />
              </button>

              <button
                type="button"
                className="rounded-lg p-2 text-zinc-500 hover:bg-zinc-100"
              >
                <ImagePlus size={18} />
              </button>
            </div>

            <button
              type="submit"
              disabled={
                disabled || !value.trim()
              }
              className="flex h-9 w-9 items-center justify-center rounded-xl bg-zinc-950 text-white hover:bg-zinc-800 disabled:cursor-not-allowed disabled:opacity-40"
            >
              {disabled ? (
                <Loader2
                  size={17}
                  className="animate-spin"
                />
              ) : (
                <ArrowUp size={17} />
              )}
            </button>
          </div>
        </div>

        <p className="mt-2 text-center text-[11px] text-zinc-400">
          Business AI uses approved tools for live
          business facts.
        </p>
      </form>
    </div>
  );
}
