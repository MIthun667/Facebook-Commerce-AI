import { InventoryCard } from "./inventory-card";
import { ProductListCard } from "./product-list-card";

import type { ToolResult } from "@/types/ai";

interface ToolResultRendererProps {
  toolResult: ToolResult;
}

export function ToolResultRenderer({
  toolResult,
}: ToolResultRendererProps) {
  switch (toolResult.tool) {
    case "get_inventory":
      return (
        <InventoryCard
          toolResult={toolResult}
        />
      );

    case "list_products":
      return (
        <ProductListCard
          toolResult={toolResult}
        />
      );

    case "get_product":
      return (
        <InventoryCard
          toolResult={toolResult}
        />
      );

    default:
      return null;
  }
}
