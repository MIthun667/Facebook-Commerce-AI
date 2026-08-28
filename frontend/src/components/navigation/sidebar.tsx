"use client";

import {
  BarChart3,
  Bot,
  Command,
  Inbox,
  Megaphone,
  Package,
  Settings,
  Users,
} from "lucide-react";

const navigation = [
  {
    label: "Command Center",
    icon: Command,
    active: true,
  },
  {
    label: "Inbox",
    icon: Inbox,
  },
  {
    label: "Commerce",
    icon: Package,
  },
  {
    label: "Growth",
    icon: Megaphone,
  },
  {
    label: "Customers",
    icon: Users,
  },
  {
    label: "Analytics",
    icon: BarChart3,
  },
  {
    label: "AI Control",
    icon: Bot,
  },
];

export function Sidebar() {
  return (
    <aside className="flex h-screen w-[220px] shrink-0 flex-col border-r border-zinc-200 bg-white">
      <div className="flex h-16 items-center border-b border-zinc-200 px-5">
        <div className="flex h-9 w-9 items-center justify-center rounded-xl bg-zinc-950 text-sm font-semibold text-white">
          AI
        </div>

        <div className="ml-3">
          <p className="text-sm font-semibold text-zinc-950">
            Commerce AI
          </p>

          <p className="text-xs text-zinc-500">
            Business OS
          </p>
        </div>
      </div>

      <nav className="flex-1 space-y-1 p-3">
        {navigation.map((item) => {
          const Icon = item.icon;

          return (
            <button
              key={item.label}
              className={[
                "flex w-full items-center gap-3 rounded-lg px-3 py-2.5 text-left text-sm transition",
                item.active
                  ? "bg-zinc-100 font-medium text-zinc-950"
                  : "text-zinc-600 hover:bg-zinc-50 hover:text-zinc-950",
              ].join(" ")}
            >
              <Icon size={18} strokeWidth={1.8} />
              {item.label}
            </button>
          );
        })}
      </nav>

      <div className="border-t border-zinc-200 p-3">
        <button className="flex w-full items-center gap-3 rounded-lg px-3 py-2.5 text-sm text-zinc-600 hover:bg-zinc-50">
          <Settings size={18} strokeWidth={1.8} />
          Settings
        </button>
      </div>
    </aside>
  );
}
