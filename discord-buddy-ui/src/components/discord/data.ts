export type Member = {
  name: string;
  color: string;
  status: "online" | "idle" | "dnd" | "offline";
  statusLabel: string;
  bot?: boolean;
  crown?: boolean;
  avatar: string;
};

export const memberGroups: { title: string; members: Member[] }[] = [
  {
    title: "QUẢN TRỊ — 1",
    members: [
      {
        name: "TrungPM",
        color: "text-dc-name-orange",
        status: "online",
        statusLabel: "Online",
        crown: true,
        avatar: "oklch(0.55 0.14 40)",
      },
    ],
  },
  {
    title: "LEAD — 2",
    members: [
      {
        name: "MinhDev",
        color: "text-dc-name-purple",
        status: "online",
        statusLabel: "Online",
        avatar: "oklch(0.5 0.16 290)",
      },
      {
        name: "LinhDesign",
        color: "text-dc-name-green",
        status: "online",
        statusLabel: "Online",
        avatar: "oklch(0.55 0.15 160)",
      },
    ],
  },
  {
    title: "THÀNH VIÊN — 4",
    members: [
      {
        name: "DatPham",
        color: "text-dc-name-purple",
        status: "online",
        statusLabel: "Online",
        avatar: "oklch(0.5 0.13 320)",
      },
      {
        name: "KienDev",
        color: "text-dc-name-blue",
        status: "dnd",
        statusLabel: "Đang bận",
        avatar: "oklch(0.5 0.12 240)",
      },
      {
        name: "PhucTester",
        color: "text-dc-name-blue",
        status: "online",
        statusLabel: "Online",
        avatar: "oklch(0.52 0.1 210)",
      },
      {
        name: "MaiWriter",
        color: "text-dc-name-orange",
        status: "idle",
        statusLabel: "Vắng mặt",
        avatar: "oklch(0.58 0.14 20)",
      },
    ],
  },
  {
    title: "AI BOT — 1",
    members: [
      {
        name: "AI Agent",
        color: "text-dc-name-blue",
        status: "online",
        statusLabel: "Online",
        bot: true,
        avatar: "oklch(0.5 0.12 250)",
      },
    ],
  },
  {
    title: "OFFLINE — 3",
    members: [
      {
        name: "HuyDev",
        color: "text-dc-dim",
        status: "offline",
        statusLabel: "",
        avatar: "oklch(0.4 0.01 275)",
      },
      {
        name: "NamDesigner",
        color: "text-dc-dim",
        status: "offline",
        statusLabel: "",
        avatar: "oklch(0.4 0.01 275)",
      },
      {
        name: "BaoPM",
        color: "text-dc-dim",
        status: "offline",
        statusLabel: "Offline",
        avatar: "oklch(0.4 0.01 275)",
      },
    ],
  },
];

export type ChannelKind = "text" | "voice" | "announcement" | "calendar" | "folder" | "pin" | "locked";

export type Channel = { id: string; name: string; kind: ChannelKind };

export const channelGroups: { title: string; channels: Channel[] }[] = [
  {
    title: "SỰ KIỆN",
    channels: [{ id: "su-kien", name: "sự-kiện", kind: "calendar" }],
  },
  {
    title: "KÊNH THÔNG TIN",
    channels: [
      { id: "general", name: "general", kind: "text" },
      { id: "thong-bao-chung", name: "thông-báo-chung", kind: "announcement" },
      { id: "lich-trinh", name: "lịch-trình", kind: "calendar" },
      { id: "tai-lieu", name: "tài-liệu", kind: "folder" },
      { id: "quy-dinh", name: "quy-định", kind: "pin" },
    ],
  },
  {
    title: "THẢO LUẬN",
    channels: [
      { id: "thao-luan-chung", name: "thảo-luận-chung", kind: "text" },
      { id: "hoi-dap", name: "hỏi-đáp", kind: "text" },
      { id: "gop-y", name: "góp-ý", kind: "text" },
    ],
  },
  {
    title: "DỰ ÁN",
    channels: [
      { id: "du-an-alpha", name: "dự-án-alpha", kind: "text" },
      { id: "du-an-beta", name: "dự-án-beta", kind: "text" },
    ],
  },
  {
    title: "AI AGENT",
    channels: [{ id: "ai-agent", name: "ai-agent", kind: "locked" }],
  },
  {
    title: "VOICE CHANNELS",
    channels: [
      { id: "voice-general", name: "General", kind: "voice" },
      { id: "voice-hop-nhom", name: "Họp nhóm", kind: "locked" },
      { id: "voice-music", name: "Music", kind: "voice" },
    ],
  },
];

export const channelTopics: Record<string, string> = {
  general: "Kênh chat chung của team",
  "thong-bao-chung": "Thông báo quan trọng từ ban quản trị",
  "tai-lieu": "Tài liệu thiết kế & kỹ thuật",
  "du-an-alpha": "Tiến độ dự án Alpha",
};

export const channelRoutes: Record<string, string> = {
  general: "/",
  "thong-bao-chung": "/thong-bao-chung",
  "tai-lieu": "/tai-lieu",
  "ai-agent": "/ai-agent",
};

export type ChannelItem = {
  id: number;
  author: string;
  color: string;
  avatar: string;
  time: string;
  title: string;
  body: string;
  pinned?: boolean;
  everyone?: boolean;
};

export const announcementSeed: ChannelItem[] = [
  {
    id: 1,
    author: "TrungPM",
    color: "text-dc-name-orange",
    avatar: "oklch(0.55 0.14 40)",
    time: "Hôm qua lúc 17:40",
    title: "📌 Lịch nghỉ lễ tháng này",
    body: "Team sẽ nghỉ 2 ngày cuối tuần tới. Mọi task deadline vui lòng hoàn tất trước thứ Sáu.",
    pinned: true,
    everyone: true,
  },
  {
    id: 2,
    author: "MinhDev",
    color: "text-dc-name-purple",
    avatar: "oklch(0.5 0.16 290)",
    time: "Hôm nay lúc 08:05",
    title: "🚀 Release v2.1 lên staging",
    body: "Bản build mới đã lên staging, mọi người test giúp phần đăng nhập và thanh toán nhé.",
  },
];

export const documentSeed: ChannelItem[] = [
  {
    id: 1,
    author: "MaiWriter",
    color: "text-dc-name-orange",
    avatar: "oklch(0.58 0.14 20)",
    time: "3 ngày trước",
    title: "📄 Hướng dẫn nộp bài",
    body: "Bước 1: Đăng nhập hệ thống nộp bài.\nBước 2: Chọn dự án Alpha.\nBước 3: Tải file lên và bấm Nộp bài trước 23:59 ngày hạn chót.",
  },
  {
    id: 2,
    author: "TrungPM",
    color: "text-dc-name-orange",
    avatar: "oklch(0.55 0.14 40)",
    time: "1 tuần trước",
    title: "📋 Quy định dự án Alpha",
    body: "Mọi thay đổi scope phải được duyệt qua kênh #thảo-luận-chung trước khi merge. Code review bắt buộc có ít nhất 1 approve.",
  },
];