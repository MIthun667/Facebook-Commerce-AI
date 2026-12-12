import { Bot } from "lucide-react";

import { ToolResultRenderer } from "./tool-result-renderer";

import type { ChatMessage as ChatMessageType } from "@/types/ai";

interface ChatMessageProps {
  message: ChatMessageType;
}

export function ChatMessage({
  message,
}: ChatMessageProps) {
  if (message.role === "user") {
    return (
      <div className="flex justify-end">
        <div className="max-w-[75%] rounded-2xl rounded-br-md bg-zinc-950 px-4 py-3 text-sm leading-6 text-white">
          {message.content}
        </div>
      </div>
    );
  }

  return (
    <div className="flex max-w-3xl items-start gap-3">
      <div className="mt-0.5 flex h-8 w-8 shrink-0 items-center justify-center rounded-lg border border-zinc-200 bg-white">
        <Bot
          size={16}
          className="text-zinc-700"
        />
      </div>

      <div className="min-w-0 flex-1">
        <p className="text-xs font-medium text-zinc-500">
          Business AI
        </p>

        <p className="mt-1 whitespace-pre-wrap text-sm leading-6 text-zinc-800">
          {message.content}
        </p>

        {message.toolResults?.map(
          (toolResult, index) => (
            <ToolResultRenderer
              key={`${toolResult.tool}-${index}`}
              toolResult={toolResult}
            />
          ),
        )}
      </div>
    </div>
  );
}
