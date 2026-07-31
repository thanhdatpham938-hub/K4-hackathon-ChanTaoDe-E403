import { Link } from "@tanstack/react-router";
import {
  Calendar,
  ChevronDown,
  Compass,
  Crown,
  Folder,
  Hash,
  Headphones,
  Lock,
  Megaphone,
  Mic,
  Pin,
  Plus,
  Settings,
  UserPlus,
  Volume2,
} from "lucide-react";
import { Avatar } from "@/components/discord/Avatar";
import {
  channelGroups,
  channelRoutes,
  memberGroups,
  type ChannelKind,
} from "@/components/discord/data";

export const channelIcon: Record<ChannelKind, typeof Hash> = {
  text: Hash,
  voice: Volume2,
  announcement: Megaphone,
  calendar: Calendar,
  folder: Folder,
  pin: Pin,
  locked: Lock,
};

export function DiscordShell({
  activeId,
  children,
}: {
  activeId: string;
  children: React.ReactNode;
}) {
  return (
    <main className="flex h-screen w-full overflow-hidden bg-dc-chat text-dc-text">
      <nav className="flex w-[72px] shrink-0 flex-col items-center gap-2 bg-dc-rail py-3">
        {[
          { label: "DC", bg: "var(--dc-blurple)" },
          { label: "TA", bg: "oklch(0.5 0.16 290)", active: true },
          { label: "</>", bg: "oklch(0.28 0.01 275)" },
          { label: "👥", bg: "oklch(0.45 0.12 250)" },
          { label: "📸", bg: "oklch(0.55 0.19 350)" },
          { label: "🎮", bg: "oklch(0.78 0.16 85)" },
        ].map((s, i) => (
          <button
            key={i}
            className="group relative flex h-12 w-12 items-center justify-center rounded-3xl text-sm font-semibold text-dc-text transition-all duration-200 hover:rounded-2xl"
            style={{ backgroundColor: s.bg }}
          >
            {s.active && <span className="absolute -left-3 h-9 w-1 rounded-r-full bg-dc-text" />}
            {s.label}
          </button>
        ))}
        <button className="flex h-12 w-12 items-center justify-center rounded-3xl bg-dc-hover text-dc-green transition-all hover:rounded-2xl hover:bg-dc-green hover:text-dc-rail">
          <Plus className="h-6 w-6" />
        </button>
        <button className="flex h-12 w-12 items-center justify-center rounded-3xl bg-dc-hover text-dc-green transition-all hover:rounded-2xl hover:bg-dc-green hover:text-dc-rail">
          <Compass className="h-6 w-6" />
        </button>
      </nav>

      <aside className="flex w-60 shrink-0 flex-col bg-dc-sidebar">
        <button className="flex h-12 shrink-0 items-center justify-between border-b border-dc-header-border px-4 text-[15px] font-semibold hover:bg-dc-hover/50">
          Team Alpha
          <ChevronDown className="h-4 w-4 text-dc-muted" />
        </button>

        <div className="flex-1 space-y-4 overflow-y-auto px-2 py-3">
          {channelGroups.map((group) => (
            <div key={group.title}>
              <div className="flex items-center gap-0.5 px-1 pb-1 text-[11px] font-bold tracking-wide text-dc-muted">
                <ChevronDown className="h-3 w-3" />
                {group.title}
              </div>
              {group.channels.map((ch) => {
                const Icon = channelIcon[ch.kind];
                const active = ch.id === activeId;
                const cls = `group mb-0.5 flex w-full items-center gap-1.5 rounded px-2 py-1.5 text-[15px] transition-colors ${
                  active
                    ? "bg-dc-active text-dc-text"
                    : "text-dc-muted hover:bg-dc-hover hover:text-dc-text"
                }`;
                const inner = (
                  <>
                    <Icon className="h-5 w-5 shrink-0 text-dc-dim" />
                    <span className="truncate">{ch.name}</span>
                    {active && <UserPlus className="ml-auto h-4 w-4 text-dc-dim" />}
                  </>
                );
                const route = channelRoutes[ch.id];
                return route ? (
                  <Link key={ch.id} to={route} className={cls}>
                    {inner}
                  </Link>
                ) : (
                  <button key={ch.id} className={cls}>
                    {inner}
                  </button>
                );
              })}
            </div>
          ))}
        </div>

        <div className="flex h-14 shrink-0 items-center gap-2 bg-dc-rail px-2">
          <Avatar name="DatPham" color="oklch(0.5 0.13 320)" size={32} status="online" />
          <div className="min-w-0 leading-tight">
            <div className="truncate text-sm font-semibold">DatPham</div>
            <div className="text-xs text-dc-muted">#1234</div>
          </div>
          <div className="ml-auto flex text-dc-muted">
            <button className="rounded p-1.5 hover:bg-dc-hover">
              <Mic className="h-5 w-5" />
            </button>
            <button className="rounded p-1.5 hover:bg-dc-hover">
              <Headphones className="h-5 w-5" />
            </button>
            <button className="rounded p-1.5 hover:bg-dc-hover">
              <Settings className="h-5 w-5" />
            </button>
          </div>
        </div>
      </aside>

      {children}
    </main>
  );
}

export function MemberList() {
  return (
    <aside className="hidden w-60 shrink-0 space-y-5 overflow-y-auto bg-dc-members px-2 py-4 lg:block">
      {memberGroups.map((group) => (
        <div key={group.title}>
          <div className="px-2 pb-1 text-[11px] font-bold tracking-wide text-dc-muted">
            {group.title}
          </div>
          {group.members.map((mem) => (
            <button
              key={mem.name}
              className="flex w-full items-center gap-3 rounded px-2 py-1.5 text-left hover:bg-dc-hover"
            >
              <Avatar name={mem.name} color={mem.avatar} size={32} status={mem.status} bot={mem.bot} />
              <div className="min-w-0 leading-tight">
                <div className="flex items-center gap-1">
                  <span className={`truncate text-[15px] font-medium ${mem.color}`}>{mem.name}</span>
                  {mem.crown && <Crown className="h-3.5 w-3.5 text-dc-yellow" />}
                  {mem.bot && (
                    <span className="rounded bg-dc-blurple px-1 text-[10px] font-bold text-dc-text">
                      BOT
                    </span>
                  )}
                </div>
                {mem.statusLabel && <div className="text-xs text-dc-muted">{mem.statusLabel}</div>}
              </div>
            </button>
          ))}
        </div>
      ))}
    </aside>
  );
}
