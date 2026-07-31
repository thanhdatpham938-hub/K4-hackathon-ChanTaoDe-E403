import { createChannelStore } from "@/lib/shared-store";

export type Turn = { id: number; role: "user" | "bot"; time: string; text: string; sources?: string[] };

const seed: Turn[] = [
  {
    id: 1,
    role: "bot",
    time: "Hôm nay lúc 08:00",
    text: "Xin chào DatPham 👋 Đây là kênh riêng giữa bạn và AI Agent. Gõ lệnh hoặc hỏi bất cứ điều gì về dự án nhé.",
  },
];

export const aiAgentStore = createChannelStore(seed, "discord-buddy-ui:ai-agent-turns");
