"use client";

import {
  useEffect,
  useRef,
  useState,
} from "react";

import { BusinessPulseCard } from "./business-pulse-card";
import { ChatComposer } from "./chat-composer";
import { ChatMessage } from "./chat-message";

import { sendBusinessMessage } from "@/lib/api";
import type {
  ChatMessage as ChatMessageType,
} from "@/types/ai";

interface BusinessChatProps {
  businessName: string;
  token: string;
}

export function BusinessChat({
  businessName,
  token,
}: BusinessChatProps) {
  const [messages, setMessages] = useState<
    ChatMessageType[]
  >([]);

  const [sending, setSending] =
    useState(false);

  const [error, setError] =
    useState<string | null>(null);

  const bottomRef =
    useRef<HTMLDivElement | null>(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({
      behavior: "smooth",
    });
  }, [messages, sending]);

  async function handleSend(
    content: string,
  ) {
    const userMessage: ChatMessageType = {
      id: crypto.randomUUID(),
      role: "user",
      content,
      createdAt: new Date(),
    };

    setMessages((current) => [
      ...current,
      userMessage,
    ]);

    setSending(true);
    setError(null);

    try {
      const response =
        await sendBusinessMessage(
          token,
          content,
        );

      const assistantMessage: ChatMessageType =
        {
          id: crypto.randomUUID(),
          role: "assistant",
          content: response.message,
          toolResults:
            response.tool_results,
          createdAt: new Date(),
        };

      setMessages((current) => [
        ...current,
        assistantMessage,
      ]);
    } catch (err) {
      setError(
        err instanceof Error
          ? err.message
          : "Business AI request failed.",
      );
    } finally {
      setSending(false);
    }
  }

  return (
    <main className="flex min-w-0 flex-1 flex-col bg-[#fafafa]">
      <header className="flex h-16 shrink-0 items-center justify-between border-b border-zinc-200 bg-white px-6">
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
          {messages.length === 0 ? (
            <>
              <div className="mb-7">
                <p className="text-sm text-zinc-500">
                  Business AI
                </p>

                <h2 className="mt-2 text-2xl font-semibold tracking-tight text-zinc-950">
                  What do you want to work on?
                </h2>

                <p className="mt-2 max-w-xl text-sm leading-6 text-zinc-600">
                  Ask about products, inventory,
                  customers, orders, campaigns, or
                  business performance.
                </p>
              </div>

              <BusinessPulseCard />

              <div className="mt-5 flex flex-wrap gap-2">
                {[
                  "Show me my products",
                  "How much Black XL stock do I have?",
                  "What is my T-shirt price?",
                ].map((prompt) => (
                  <button
                    key={prompt}
                    onClick={() =>
                      void handleSend(prompt)
                    }
                    className="rounded-full border border-zinc-200 bg-white px-3.5 py-2 text-xs text-zinc-700 transition hover:border-zinc-300 hover:bg-zinc-50"
                  >
                    {prompt}
                  </button>
                ))}
              </div>
            </>
          ) : (
            <div className="space-y-7">
              {messages.map((message) => (
                <ChatMessage
                  key={message.id}
                  message={message}
                />
              ))}

              {sending && (
                <div className="flex items-center gap-3 text-sm text-zinc-500">
                  <div className="h-2 w-2 animate-pulse rounded-full bg-zinc-400" />
                  Business AI is working...
                </div>
              )}

              {error && (
                <div className="rounded-xl border border-red-200 bg-red-50 px-4 py-3 text-sm text-red-700">
                  {error}
                </div>
              )}

              <div ref={bottomRef} />
            </div>
          )}
        </div>
      </div>

      <ChatComposer
        onSend={handleSend}
        disabled={sending}
      />
    </main>
  );
}
