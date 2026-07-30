import { createFileRoute } from "@tanstack/react-router";
import { useEffect, useRef, useState } from "react";
import {
  Bell,
  HelpCircle,
  Megaphone,
  Pin,
  Plus,
  Search,
  Send,
  Smile,
  Sparkle,
  UserPlus,
  Users,
} from "lucide-react";
import { Avatar } from "@/components/discord/Avatar";
import { DiscordShell, MemberList } from "@/components/discord/Shell";

export const Route = createFileRoute("/thong-bao-chung")({
  head: () => ({
    meta: [
      { title: "#thông-báo-chung — Team Alpha" },
      {
        name: "description",
        content:
          "Kênh thông báo chung của Team Alpha: soạn và đăng thông báo cho toàn bộ thành viên.",
      },
      { property: "og:title", content: "#thông-báo-chung — Team Alpha" },
      {
        property: "og:description",
        content: "Soạn thông báo mới và xem lịch sử thông báo của server.",
      },
      { property: "og:type", content: "website" },
      { name: "twitter:card", content: "summary_large_image" },
    ],
  }),
  component: AnnouncementsPage,
});

type Announcement = {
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

const seed: Announcement[] = [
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

function AnnouncementsPage() {
  const [items, setItems] = useState<Announcement[]>(seed);
  const [title, setTitle] = useState("");
  const [body, setBody] = useState("");
  const [pinned, setPinned] = useState(false);
  const [everyone, setEveryone] = useState(true);
  const bottomRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [items]);

  const publish = () => {
    const text = body.trim();
    if (!text) return;
    setItems((prev) => [
      ...prev,
      {
        id: Date.now(),
        author: "DatPham",
        color: "text-dc-name-purple",
        avatar: "oklch(0.5 0.13 320)",
        time: `Hôm nay lúc ${new Date().toLocaleTimeString("vi-VN", {
          hour: "2-digit",
          minute: "2-digit",
        })}`,
        title: title.trim() || "📢 Thông báo mới",
        body: text,
        pinned,
        everyone,
      },
    ]);
    setTitle("");
    setBody("");
    setPinned(false);
  };

  return (
    <DiscordShell activeId="thong-bao-chung">
      <section className="flex min-w-0 flex-1 flex-col bg-dc-chat">
        <header className="flex h-12 shrink-0 items-center gap-3 border-b border-dc-header-border px-4">
          <Megaphone className="h-6 w-6 text-dc-dim" />
          <h1 className="text-[15px] font-semibold">thông-báo-chung</h1>
          <span className="h-6 w-px bg-dc-hover" />
          <p className="truncate text-sm text-dc-muted">
            Thông báo quan trọng từ ban quản trị
          </p>
          <div className="ml-auto flex items-center gap-3 text-dc-muted">
            <Pin className="h-5 w-5 cursor-pointer hover:text-dc-text" />
            <Bell className="h-5 w-5 cursor-pointer hover:text-dc-text" />
            <UserPlus className="h-5 w-5 cursor-pointer hover:text-dc-text" />
            <Users className="h-5 w-5 cursor-pointer hover:text-dc-text" />
            <div className="flex items-center gap-2 rounded bg-dc-rail px-2 py-1">
              <input
                placeholder="Search"
                className="w-32 bg-transparent text-sm outline-none placeholder:text-dc-dim"
              />
              <Search className="h-4 w-4" />
            </div>
            <HelpCircle className="h-5 w-5 cursor-pointer hover:text-dc-text" />
          </div>
        </header>

        <div className="flex-1 space-y-5 overflow-y-auto px-4 py-5">
          {items.map((a) => (
            <article key={a.id} className="flex gap-4">
              <Avatar name={a.author} color={a.avatar} size={40} />
              <div className="min-w-0 flex-1">
                <div className="flex flex-wrap items-center gap-2">
                  <span className={`text-[15px] font-semibold ${a.color}`}>{a.author}</span>
                  <span className="text-xs text-dc-dim">{a.time}</span>
                  {a.pinned && (
                    <span className="flex items-center gap-1 rounded bg-dc-hover px-1.5 text-[10px] font-bold text-dc-muted">
                      <Pin className="h-3 w-3" /> ĐÃ GHIM
                    </span>
                  )}
                </div>
                <div className="mt-1 space-y-2 rounded border-l-4 border-dc-yellow bg-dc-embed px-4 py-3">
                  <p className="text-[15px] font-bold">{a.title}</p>
                  {a.everyone && (
                    <span className="inline-block rounded bg-dc-link/15 px-1 text-[15px] text-dc-link">
                      @everyone
                    </span>
                  )}
                  <p className="whitespace-pre-wrap text-[15px] leading-[22px]">{a.body}</p>
                </div>
              </div>
            </article>
          ))}
          <div ref={bottomRef} />
        </div>

        <div className="px-4 pb-6">
          <div className="rounded-lg bg-dc-input p-3">
            <div className="mb-2 flex items-center gap-2 text-[11px] font-bold tracking-wide text-dc-muted">
              <Sparkle className="h-3.5 w-3.5" /> TẠO THÔNG BÁO MỚI
            </div>
            <input
              value={title}
              onChange={(e) => setTitle(e.target.value)}
              placeholder="Tiêu đề thông báo (tuỳ chọn)"
              className="mb-2 w-full bg-transparent text-[15px] font-semibold outline-none placeholder:text-dc-dim"
            />
            <textarea
              value={body}
              onChange={(e) => setBody(e.target.value)}
              onKeyDown={(e) => {
                if (e.key === "Enter" && (e.metaKey || e.ctrlKey)) publish();
              }}
              rows={3}
              placeholder="Nội dung thông báo… (Ctrl/⌘ + Enter để đăng)"
              className="w-full resize-none bg-transparent text-[15px] leading-[22px] outline-none placeholder:text-dc-dim"
            />
            <div className="mt-2 flex flex-wrap items-center gap-2 border-t border-dc-header-border pt-2">
              <button className="flex h-6 w-6 items-center justify-center rounded-full bg-dc-muted text-dc-input">
                <Plus className="h-4 w-4" />
              </button>
              <Smile className="h-5 w-5 cursor-pointer text-dc-muted hover:text-dc-text" />
              <button
                onClick={() => setEveryone((v) => !v)}
                className={`rounded px-2 py-1 text-xs font-semibold ${
                  everyone ? "bg-dc-link/20 text-dc-link" : "bg-dc-hover text-dc-muted"
                }`}
              >
                @everyone
              </button>
              <button
                onClick={() => setPinned((v) => !v)}
                className={`flex items-center gap-1 rounded px-2 py-1 text-xs font-semibold ${
                  pinned ? "bg-dc-yellow/20 text-dc-yellow" : "bg-dc-hover text-dc-muted"
                }`}
              >
                <Pin className="h-3.5 w-3.5" /> Ghim
              </button>
              <button
                onClick={publish}
                disabled={!body.trim()}
                className="ml-auto flex items-center gap-2 rounded bg-dc-blurple px-3 py-1.5 text-sm font-semibold text-dc-text disabled:opacity-40"
              >
                <Send className="h-4 w-4" /> Đăng thông báo
              </button>
            </div>
          </div>
        </div>
      </section>
      <MemberList />
    </DiscordShell>
  );
}