import { createChannelStore } from "@/lib/shared-store";

export type Msg = {
  id: number;
  author: string;
  color: string;
  avatar: string;
  time: string;
  bot?: boolean;
  lines?: string[];
  reactions?: { emoji: string; count: number }[];
  file?: { name: string; size: string };
  mentionsChannel?: boolean;
  summary?: boolean;
};

const seed: Msg[] = [
  {
    id: 1,
    author: "MinhDev",
    color: "text-dc-name-purple",
    avatar: "oklch(0.5 0.16 290)",
    time: "Hôm nay lúc 09:15",
    lines: [
      "Chào mọi người! 👋",
      "Hôm nay chúng ta có cuộc họp sprint lúc 10:00 AM nhé.",
      "Mọi người chuẩn bị báo cáo tiến độ giúp mình nhé.",
    ],
    reactions: [
      { emoji: "👍", count: 6 },
      { emoji: "✅", count: 3 },
    ],
  },
  {
    id: 2,
    author: "LinhDesign",
    color: "text-dc-name-green",
    avatar: "oklch(0.55 0.15 160)",
    time: "Hôm nay lúc 09:17",
    lines: ["Mình đã upload file thiết kế mới nhất lên kênh #tài-liệu nha mọi người."],
    file: { name: "UI_Design_v2.fig", size: "12.4 MB" },
  },
  {
    id: 3,
    author: "TrungPM",
    color: "text-dc-name-orange",
    avatar: "oklch(0.55 0.14 40)",
    time: "Hôm nay lúc 09:22",
    lines: ["Mình đã cập nhật tiến độ ở kênh #dự-án-alpha rồi nhé."],
    reactions: [
      { emoji: "👍", count: 2 },
      { emoji: "🎉", count: 1 },
    ],
  },
  {
    id: 4,
    author: "AI Agent",
    color: "text-dc-name-blue",
    avatar: "oklch(0.5 0.12 250)",
    time: "Hôm nay lúc 09:30",
    bot: true,
    summary: true,
  },
  {
    id: 5,
    author: "DatPham",
    color: "text-dc-name-purple",
    avatar: "oklch(0.5 0.13 320)",
    time: "Hôm nay lúc 09:35",
    lines: ["Ok, cảm ơn mọi người! 💪"],
  },
];

export const generalChatStore = createChannelStore(seed, "discord-buddy-ui:general-chat");
