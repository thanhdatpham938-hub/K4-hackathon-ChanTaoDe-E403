export type AgentReply = {
  answer: string;
  sources: string[];
  confidence: number;
  tool_used: string;
  was_blocked: boolean;
};

// Kiến thức của AI nằm ở kho tin nhắn phía backend (do bot Discord nạp), nên
// request chỉ cần gửi câu hỏi — không đính kèm nội dung kênh như trước.
export async function askAgent(question: string): Promise<AgentReply> {
  const res = await fetch("/api/ask", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ question }),
  });
  if (!res.ok) {
    throw new Error(`Agent API error: ${res.status}`);
  }
  return res.json();
}
