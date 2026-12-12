export interface ToolResult {
  tool: string;
  arguments: Record<string, unknown>;
  result: Record<string, unknown>;
}

export interface BusinessAIResponse {
  message: string;
  model: string;
  tool_results: ToolResult[];
}

export type ChatRole = "user" | "assistant";

export interface ChatMessage {
  id: string;
  role: ChatRole;
  content: string;
  toolResults?: ToolResult[];
  createdAt: Date;
}
