import { createFileRoute } from "@tanstack/react-router";
import { useEffect, useRef, useState, useSyncExternalStore } from "react";
import {
  Bell,
  FileText,
  Folder,
  HelpCircle,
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
import { documentsStore } from "@/lib/documents-store";

export const Route = createFileRoute("/tai-lieu")({
  head: () => ({
    meta: [
      { title: "#tài-liệu — Team Alpha" },
      {
        name: "description",
        content: "Kênh tài liệu của Team Alpha: hướng dẫn thao tác và quy định dự án.",
      },
      { property: "og:title", content: "#tài-liệu — Team Alpha" },
      {
        property: "og:description",
        content: "Soạn và tra cứu tài liệu hướng dẫn của server.",
      },
      { property: "og:type", content: "website" },
      { name: "twitter:card", content: "summary_large_image" },
    ],
  }),
  component: DocumentsPage,
});

function DocumentsPage() {
  const items = useSyncExternalStore(
    documentsStore.subscribe,
    documentsStore.getItems,
    documentsStore.getItems,
  );
  const [title, setTitle] = useState("");
  const [body, setBody] = useState("");
  const bottomRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    documentsStore.hydrate();
  }, []);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [items]);

  const publish = () => {
    const text = body.trim();
    if (!text) return;
    documentsStore.addItem({
      id: Date.now(),
      author: "DatPham",
      color: "text-dc-name-purple",
      avatar: "oklch(0.5 0.13 320)",
      time: `Hôm nay lúc ${new Date().toLocaleTimeString("vi-VN", {
        hour: "2-digit",
        minute: "2-digit",
      })}`,
      title: title.trim() || "📄 Tài liệu mới",
      body: text,
    });
    setTitle("");
    setBody("");
  };

  return (
    <DiscordShell activeId="tai-lieu">
      <section className="flex min-w-0 flex-1 flex-col bg-dc-chat">
        <header className="flex h-12 shrink-0 items-center gap-3 border-b border-dc-header-border px-4">
          <Folder className="h-6 w-6 text-dc-dim" />
          <h1 className="text-[15px] font-semibold">tài-liệu</h1>
          <span className="h-6 w-px bg-dc-hover" />
          <p className="truncate text-sm text-dc-muted">Tài liệu thiết kế & kỹ thuật</p>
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
          {items.map((d) => (
            <article key={d.id} className="flex gap-4">
              <Avatar name={d.author} color={d.avatar} size={40} />
              <div className="min-w-0 flex-1">
                <div className="flex flex-wrap items-center gap-2">
                  <span className={`text-[15px] font-semibold ${d.color}`}>{d.author}</span>
                  <span className="text-xs text-dc-dim">{d.time}</span>
                </div>
                <div className="mt-1 space-y-2 rounded border-l-4 border-dc-link bg-dc-embed px-4 py-3">
                  <p className="flex items-center gap-2 text-[15px] font-bold">
                    <FileText className="h-4 w-4 text-dc-link" />
                    {d.title}
                  </p>
                  <p className="whitespace-pre-wrap text-[15px] leading-[22px]">{d.body}</p>
                </div>
              </div>
            </article>
          ))}
          <div ref={bottomRef} />
        </div>

        <div className="px-4 pb-6">
          <div className="rounded-lg bg-dc-input p-3">
            <div className="mb-2 flex items-center gap-2 text-[11px] font-bold tracking-wide text-dc-muted">
              <Sparkle className="h-3.5 w-3.5" /> THÊM TÀI LIỆU MỚI
            </div>
            <input
              value={title}
              onChange={(e) => setTitle(e.target.value)}
              placeholder="Tiêu đề tài liệu (tuỳ chọn)"
              className="mb-2 w-full bg-transparent text-[15px] font-semibold outline-none placeholder:text-dc-dim"
            />
            <textarea
              value={body}
              onChange={(e) => setBody(e.target.value)}
              onKeyDown={(e) => {
                if (e.key === "Enter" && (e.metaKey || e.ctrlKey)) publish();
              }}
              rows={3}
              placeholder="Nội dung tài liệu / hướng dẫn… (Ctrl/⌘ + Enter để lưu)"
              className="w-full resize-none bg-transparent text-[15px] leading-[22px] outline-none placeholder:text-dc-dim"
            />
            <div className="mt-2 flex flex-wrap items-center gap-2 border-t border-dc-header-border pt-2">
              <button className="flex h-6 w-6 items-center justify-center rounded-full bg-dc-muted text-dc-input">
                <Plus className="h-4 w-4" />
              </button>
              <Smile className="h-5 w-5 cursor-pointer text-dc-muted hover:text-dc-text" />
              <button
                onClick={publish}
                disabled={!body.trim()}
                className="ml-auto flex items-center gap-2 rounded bg-dc-blurple px-3 py-1.5 text-sm font-semibold text-dc-text disabled:opacity-40"
              >
                <Send className="h-4 w-4" /> Lưu tài liệu
              </button>
            </div>
          </div>
        </div>
      </section>
      <MemberList />
    </DiscordShell>
  );
}
