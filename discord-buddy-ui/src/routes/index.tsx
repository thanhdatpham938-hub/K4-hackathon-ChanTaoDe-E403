import { createFileRoute } from "@tanstack/react-router";
import { useEffect, useRef, useState } from "react";
import {
  Bell,
  Calendar,
  Download,
  File,
  FileText,
  Gift,
  Hash,
  HelpCircle,
  Pin,
  Plus,
  Search,
  Smile,
  Sticker,
  Users,
  UserPlus,
} from "lucide-react";
import { Avatar } from "@/components/discord/Avatar";
import { DiscordShell, MemberList } from "@/components/discord/Shell";
import {
  channelGroups,
  channelTopics,
  memberGroups,
} from "@/components/discord/data";

export const Route = createFileRoute("/")({
  head: () => ({
    meta: [
      { title: "Team Alpha — Discord UI giả lập" },
      {
        name: "description",
        content:
          "Giao diện Discord giả lập cho Team Alpha: danh sách kênh, khung chat, reaction và danh sách thành viên.",
      },
      { property: "og:title", content: "Team Alpha — Discord UI giả lập" },
      {
        property: "og:description",
        content: "Bản mô phỏng giao diện Discord với kênh, chat và thành viên.",
      },
      { property: "og:type", content: "website" },
      { name: "twitter:card", content: "summary_large_image" },
    ],
  }),
  component: Index,
});

type Msg = {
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

const baseMessages: Msg[] = [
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

const allMembers = memberGroups.flatMap((g) =>
  g.members.map((m) => ({ ...m, group: g.title })),
);

function renderLine(line: string) {
  return line.split(/([#@][^\s.,!?]+)/g).map((part, i) =>
    part.startsWith("#") || part.startsWith("@") ? (
      <span
        key={i}
        className="cursor-pointer rounded bg-dc-link/15 px-0.5 text-dc-link hover:underline"
      >
        {part}
      </span>
    ) : (
      <span key={i}>{part}</span>
    ),
  );
}

function Index() {
  const activeChannel = "general";
  const [messages, setMessages] = useState<Msg[]>(baseMessages);
  const [draft, setDraft] = useState("");
  const bottomRef = useRef<HTMLDivElement>(null);
  const inputRef = useRef<HTMLInputElement>(null);
  const [mentionQuery, setMentionQuery] = useState<string | null>(null);
  const [mentionIndex, setMentionIndex] = useState(0);

  const mentionMatches =
    mentionQuery === null
      ? []
      : allMembers
          .filter((m) => m.name.toLowerCase().includes(mentionQuery.toLowerCase()))
          .slice(0, 8);
  const showMentions = mentionQuery !== null && mentionMatches.length > 0;

  const updateDraft = (value: string) => {
    setDraft(value);
    const match = /(?:^|\s)@([^\s@]*)$/.exec(value);
    setMentionQuery(match ? match[1] : null);
    setMentionIndex(0);
  };

  const pickMention = (name: string) => {
    setDraft((d) => d.replace(/@([^\s@]*)$/, `@${name} `));
    setMentionQuery(null);
    setMentionIndex(0);
    inputRef.current?.focus();
  };

  const onKeyDown = (e: React.KeyboardEvent<HTMLInputElement>) => {
    if (showMentions) {
      if (e.key === "ArrowDown") {
        e.preventDefault();
        setMentionIndex((i) => (i + 1) % mentionMatches.length);
        return;
      }
      if (e.key === "ArrowUp") {
        e.preventDefault();
        setMentionIndex((i) => (i - 1 + mentionMatches.length) % mentionMatches.length);
        return;
      }
      if (e.key === "Enter" || e.key === "Tab") {
        e.preventDefault();
        pickMention(mentionMatches[mentionIndex].name);
        return;
      }
      if (e.key === "Escape") {
        setMentionQuery(null);
        return;
      }
    }
    if (e.key === "Enter") send();
  };

  const channelName =
    channelGroups.flatMap((g) => g.channels).find((c) => c.id === activeChannel)?.name ?? "general";

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  const send = () => {
    const text = draft.trim();
    if (!text) return;
    setMessages((m) => [
      ...m,
      {
        id: Date.now(),
        author: "DatPham",
        color: "text-dc-name-purple",
        avatar: "oklch(0.5 0.13 320)",
        time: new Date().toLocaleTimeString("vi-VN", { hour: "2-digit", minute: "2-digit" }),
        lines: [text],
      },
    ]);
    setDraft("");
    setMentionQuery(null);
  };

  return (
    <DiscordShell activeId={activeChannel}>
      {/* Chat */}
      <section className="flex min-w-0 flex-1 flex-col bg-dc-chat">
        <header className="flex h-12 shrink-0 items-center gap-3 border-b border-dc-header-border px-4">
          <Hash className="h-6 w-6 text-dc-dim" />
          <h1 className="text-[15px] font-semibold">{channelName}</h1>
          <span className="h-6 w-px bg-dc-hover" />
          <p className="truncate text-sm text-dc-muted">
            {channelTopics[activeChannel] ?? "Kênh của Team Alpha"}
          </p>
          <div className="ml-auto flex items-center gap-3 text-dc-muted">
            <Pin className="h-5 w-5 cursor-pointer hover:text-dc-text" />
            <Bell className="h-5 w-5 cursor-pointer hover:text-dc-text" />
            <UserPlus className="h-5 w-5 cursor-pointer hover:text-dc-text" />
            <Users className="h-5 w-5 cursor-pointer hover:text-dc-text" />
            <div className="flex items-center gap-2 rounded bg-dc-rail px-2 py-1">
              <input
                placeholder="Search"
                className="w-36 bg-transparent text-sm outline-none placeholder:text-dc-dim"
              />
              <Search className="h-4 w-4" />
            </div>
            <HelpCircle className="h-5 w-5 cursor-pointer hover:text-dc-text" />
          </div>
        </header>

        <div className="flex flex-1 flex-col justify-end space-y-5 overflow-y-auto px-4 py-5">
          {messages.map((m) => (
            <article key={m.id} className="flex gap-4">
              <Avatar name={m.author} color={m.avatar} size={40} bot={m.bot} />
              <div className="min-w-0 flex-1">
                <div className="flex items-center gap-2">
                  <span className={`text-[15px] font-semibold ${m.color}`}>{m.author}</span>
                  {m.bot && (
                    <span className="rounded bg-dc-blurple px-1 text-[10px] font-bold text-dc-text">
                      BOT
                    </span>
                  )}
                  <span className="text-xs text-dc-dim">{m.time}</span>
                </div>

                {m.lines?.map((line, i) => (
                  <p key={i} className="text-[15px] leading-[22px] text-dc-text">
                    {renderLine(line)}
                  </p>
                ))}

                {m.summary && <BotSummary />}

                {m.file && (
                  <div className="mt-2 flex max-w-md items-center gap-3 rounded-lg border border-dc-header-border bg-dc-embed px-3 py-3">
                    <div className="flex h-9 w-9 items-center justify-center rounded bg-dc-hover">
                      <FileText className="h-5 w-5 text-dc-link" />
                    </div>
                    <div className="min-w-0">
                      <div className="truncate text-[15px] text-dc-link hover:underline">
                        {m.file.name}
                      </div>
                      <div className="text-xs text-dc-muted">{m.file.size}</div>
                    </div>
                    <Download className="ml-auto h-5 w-5 cursor-pointer text-dc-muted hover:text-dc-text" />
                  </div>
                )}

                {m.reactions && (
                  <div className="mt-1.5 flex gap-1.5">
                    {m.reactions.map((r) => (
                      <button
                        key={r.emoji}
                        className="flex items-center gap-1.5 rounded-md border border-transparent bg-dc-hover px-2 py-0.5 text-sm hover:border-dc-link"
                      >
                        <span>{r.emoji}</span>
                        <span className="text-dc-muted">{r.count}</span>
                      </button>
                    ))}
                  </div>
                )}
              </div>
            </article>
          ))}

          <div className="relative py-1">
            <div className="h-px w-full bg-dc-red" />
            <span className="absolute -top-1.5 right-0 rounded bg-dc-red px-1.5 text-[10px] font-bold text-dc-text">
              MỚI
            </span>
          </div>
          <div ref={bottomRef} />
        </div>

        <div className="relative px-4 pb-6">
          {showMentions && (
            <div className="absolute bottom-full left-4 right-4 z-10 mb-2 overflow-hidden rounded-lg border border-dc-header-border bg-dc-sidebar shadow-2xl">
              <div className="border-b border-dc-header-border px-3 py-2 text-[11px] font-bold tracking-wide text-dc-muted">
                THÀNH VIÊN {mentionQuery ? `KHỚP "${mentionQuery}"` : "TRONG KÊNH"}
              </div>
              <ul className="max-h-64 overflow-y-auto py-1">
                {mentionMatches.map((m, i) => (
                  <li key={m.name}>
                    <button
                      onMouseEnter={() => setMentionIndex(i)}
                      onMouseDown={(e) => {
                        e.preventDefault();
                        pickMention(m.name);
                      }}
                      className={`flex w-full items-center gap-3 px-3 py-1.5 text-left ${
                        i === mentionIndex ? "bg-dc-hover" : ""
                      }`}
                    >
                      <Avatar name={m.name} color={m.avatar} size={24} status={m.status} bot={m.bot} />
                      <span className={`text-[15px] font-medium ${m.color}`}>{m.name}</span>
                      {m.bot && (
                        <span className="rounded bg-dc-blurple px-1 text-[10px] font-bold text-dc-text">
                          BOT
                        </span>
                      )}
                      <span className="ml-auto text-xs text-dc-dim">{m.group.split(" —")[0]}</span>
                    </button>
                  </li>
                ))}
              </ul>
            </div>
          )}
          <div className="flex items-center gap-3 rounded-lg bg-dc-input px-4 py-3">
            <button className="flex h-6 w-6 items-center justify-center rounded-full bg-dc-muted text-dc-input">
              <Plus className="h-4 w-4" />
            </button>
            <input
              ref={inputRef}
              value={draft}
              onChange={(e) => updateDraft(e.target.value)}
              onKeyDown={onKeyDown}
              placeholder={`Nhắn tin #${channelName}`}
              className="flex-1 bg-transparent text-[15px] outline-none placeholder:text-dc-dim"
            />
            <div className="flex items-center gap-3 text-dc-muted">
              <Gift className="h-5 w-5 cursor-pointer hover:text-dc-text" />
              <span className="cursor-pointer rounded bg-dc-muted px-1 text-[10px] font-bold text-dc-input">
                GIF
              </span>
              <Smile className="h-5 w-5 cursor-pointer hover:text-dc-text" />
              <Sticker className="h-5 w-5 cursor-pointer hover:text-dc-text" />
            </div>
          </div>
        </div>
      </section>
      <MemberList />
    </DiscordShell>
  );
}

function BotSummary() {
  return (
    <>
      <p className="text-[15px] font-bold">📣 TỔNG HỢP HÀNG NGÀY</p>
      <div className="mt-2 space-y-2 rounded border-l-4 border-dc-green bg-dc-embed px-4 py-3 text-[15px]">
        <p>
          <span className="mr-1">🟢</span>
          <span className="font-semibold">Họp sprint:</span> 10:00 AM hôm nay (Kênh:{" "}
          <span className="text-dc-link">#thông-báo-chung</span>)
        </p>
        <p>
          <File className="mr-1 inline h-4 w-4 text-dc-green" />
          <span className="font-semibold">File mới:</span> UI_Design_v2.fig (bởi LinhDesign)
        </p>
        <p>
          <Calendar className="mr-1 inline h-4 w-4 text-dc-link" />
          <span className="font-semibold">Tiến độ dự án:</span> Đã cập nhật (Kênh:{" "}
          <span className="text-dc-link">#dự-án-alpha</span>)
        </p>
      </div>
      <p className="mt-2 text-[15px]">
        Bạn có muốn xem chi tiết hơn không? Gõ{" "}
        <code className="rounded bg-dc-rail px-1.5 py-0.5 text-sm">/summary</code> để xem tổng hợp
        nhé!
      </p>
    </>
  );
}
