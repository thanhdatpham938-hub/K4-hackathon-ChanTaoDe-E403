import { createFileRoute } from "@tanstack/react-router";
import { useEffect, useRef, useState } from "react";
import {
  Bell,
  Bot,
  HelpCircle,
  Lock,
  Pin,
  Plus,
  Search,
  Send,
  Sparkle,
  UserPlus,
  Users,
} from "lucide-react";
import { Avatar } from "@/components/discord/Avatar";
import { DiscordShell } from "@/components/discord/Shell";

export const Route = createFileRoute("/ai-agent")({
  head: () => ({
    meta: [
      { title: "#ai-agent — Kênh riêng với AI Agent" },
      {
        name: "description",
        content:
          "Kênh riêng để trò chuyện với AI Agent của Team Alpha: tóm tắt, nhắc lịch và trả lời câu hỏi.",
      },
      { property: "og:title", content: "#ai-agent — Kênh riêng với AI Agent" },
      {
        property: "og:description",
        content: "Gọi AI Agent bằng lệnh nhanh và trò chuyện riêng tư.",
      },
      { property: "og:type", content: "website" },
      { name: "twitter:card", content: "summary_large_image" },
    ],
  }),
  component: AiAgentPage,
});

type Turn = { id: number; role: "user" | "bot"; time: string; text: string };

const quickCommands = [
  { cmd: "/summary", label: "Tóm tắt hoạt động hôm nay" },
  { cmd: "/tasks", label: "Danh sách task đang mở" },
  { cmd: "/standup", label: "Soạn báo cáo standup" },
  { cmd: "/remind", label: "Đặt nhắc lịch họp" },
];

const now = () =>
  `Hôm nay lúc ${new Date().toLocaleTimeString("vi-VN", { hour: "2-digit", minute: "2-digit" })}`;

const seed: Turn[] = [
  {
    id: 1,
    role: "bot",
    time: "Hôm nay lúc 08:00",
    text: "Xin chào DatPham 👋 Đây là kênh riêng giữa bạn và AI Agent. Gõ lệnh hoặc hỏi bất cứ điều gì về dự án nhé.",
  },
];

async function reply(input: string) {
  try {
    const res = await fetch("http://localhost:8000/api/chat", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ message: input, channel_id: "ai-agent" }),
    });
    if (!res.ok) {
      console.error("API error:", res.statusText);
      return "Xin lỗi, đã xảy ra lỗi kết nối với máy chủ AI.";
    }
    const data = await res.json();
    let text = data.answer;
    
    // Nối thêm thông tin source nếu có
    if (data.sources && data.sources.length > 0) {
      text += `\n\n*Nguồn tham khảo:* ${data.sources.join(", ")}`;
    }
    
    return text;
  } catch (error) {
    console.error("Fetch error:", error);
    return "Xin lỗi, không thể kết nối tới máy chủ AI Agent.";
  }
}

function AiAgentPage() {
  const [turns, setTurns] = useState<Turn[]>(seed);
  const [draft, setDraft] = useState("");
  const [typing, setTyping] = useState(false);
  const bottomRef = useRef<HTMLDivElement>(null);
  const inputRef = useRef<HTMLInputElement>(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [turns, typing]);

  const send = (value?: string) => {
    const text = (value ?? draft).trim();
    if (!text) return;
    setTurns((t) => [...t, { id: Date.now(), role: "user", time: now(), text }]);
    setDraft("");
    setTyping(true);
    inputRef.current?.focus();
    setTimeout(async () => {
      const responseText = await reply(text);
      setTyping(false);
      setTurns((t) => [...t, { id: Date.now() + 1, role: "bot", time: now(), text: responseText }]);
    }, 700);
  };

  return (
    <DiscordShell activeId="ai-agent">
      <section className="flex min-w-0 flex-1 flex-col bg-dc-chat">
        <header className="flex h-12 shrink-0 items-center gap-3 border-b border-dc-header-border px-4">
          <Lock className="h-5 w-5 text-dc-dim" />
          <h1 className="text-[15px] font-semibold">ai-agent</h1>
          <span className="rounded bg-dc-blurple px-1 text-[10px] font-bold">BOT</span>
          <span className="h-6 w-px bg-dc-hover" />
          <p className="truncate text-sm text-dc-muted">Kênh riêng — chỉ bạn và AI Agent</p>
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

        <div className="flex-1 overflow-y-auto px-4 py-6">
          <div className="mb-6 border-b border-dc-header-border pb-5">
            <div className="mb-3 flex h-16 w-16 items-center justify-center rounded-full bg-dc-blurple">
              <Bot className="h-9 w-9" />
            </div>
            <h2 className="text-3xl font-bold">Kênh riêng với AI Agent</h2>
            <p className="mt-1 text-[15px] text-dc-muted">
              Đây là nơi riêng tư để bạn gọi AI Agent xử lý việc của Team Alpha.
            </p>
          </div>

          <div className="space-y-5">
            {turns.map((t) => (
              <article key={t.id} className="flex gap-4">
                {t.role === "bot" ? (
                  <Avatar name="AI Agent" color="oklch(0.5 0.12 250)" size={40} bot />
                ) : (
                  <Avatar name="DatPham" color="oklch(0.5 0.13 320)" size={40} />
                )}
                <div className="min-w-0 flex-1">
                  <div className="flex items-center gap-2">
                    <span
                      className={`text-[15px] font-semibold ${
                        t.role === "bot" ? "text-dc-name-blue" : "text-dc-name-purple"
                      }`}
                    >
                      {t.role === "bot" ? "AI Agent" : "DatPham"}
                    </span>
                    {t.role === "bot" && (
                      <span className="rounded bg-dc-blurple px-1 text-[10px] font-bold">BOT</span>
                    )}
                    <span className="text-xs text-dc-dim">{t.time}</span>
                  </div>
                  <p className="whitespace-pre-wrap text-[15px] leading-[22px]">{t.text}</p>
                </div>
              </article>
            ))}
            {typing && (
              <div className="flex items-center gap-3 text-sm text-dc-muted">
                <Avatar name="AI Agent" color="oklch(0.5 0.12 250)" size={24} bot />
                AI Agent đang soạn tin…
              </div>
            )}
            <div ref={bottomRef} />
          </div>
        </div>

        <div className="px-4 pb-6">
          <div className="mb-2 flex flex-wrap gap-2">
            {quickCommands.map((q) => (
              <button
                key={q.cmd}
                onClick={() => send(q.cmd)}
                className="flex items-center gap-1.5 rounded-full border border-dc-header-border bg-dc-embed px-3 py-1 text-xs text-dc-muted hover:border-dc-link hover:text-dc-text"
              >
                <Sparkle className="h-3.5 w-3.5 text-dc-link" />
                <span className="font-semibold text-dc-link">{q.cmd}</span>
                {q.label}
              </button>
            ))}
          </div>
          <div className="flex items-center gap-3 rounded-lg bg-dc-input px-4 py-3">
            <button className="flex h-6 w-6 items-center justify-center rounded-full bg-dc-muted text-dc-input">
              <Plus className="h-4 w-4" />
            </button>
            <input
              ref={inputRef}
              value={draft}
              onChange={(e) => setDraft(e.target.value)}
              onKeyDown={(e) => {
                if (e.key === "Enter") send();
              }}
              placeholder="Nhắn cho AI Agent…"
              className="flex-1 bg-transparent text-[15px] outline-none placeholder:text-dc-dim"
            />
            <button
              onClick={() => send()}
              disabled={!draft.trim()}
              className="flex h-8 w-8 items-center justify-center rounded bg-dc-blurple disabled:opacity-40"
            >
              <Send className="h-4 w-4" />
            </button>
          </div>
        </div>
      </section>
    </DiscordShell>
  );
}