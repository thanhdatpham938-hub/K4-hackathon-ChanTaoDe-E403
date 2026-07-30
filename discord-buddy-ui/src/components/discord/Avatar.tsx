type Props = {
  name: string;
  color: string;
  size?: number;
  status?: "online" | "idle" | "dnd" | "offline";
  bot?: boolean;
};

const statusColor: Record<string, string> = {
  online: "bg-dc-green",
  idle: "bg-dc-yellow",
  dnd: "bg-dc-red",
  offline: "bg-dc-dim",
};

export function Avatar({ name, color, size = 32, status, bot }: Props) {
  const initials = name
    .replace(/[^\p{L}\p{N} ]/gu, "")
    .slice(0, 2)
    .toUpperCase();

  return (
    <div className="relative shrink-0" style={{ width: size, height: size }}>
      <div
        className="flex h-full w-full items-center justify-center rounded-full text-dc-text"
        style={{ backgroundColor: color, fontSize: size * 0.36 }}
      >
        {bot ? "🤖" : initials}
      </div>
      {status && (
        <span
          className={`absolute -right-0.5 -bottom-0.5 rounded-full border-[3px] border-dc-sidebar ${statusColor[status]}`}
          style={{ width: size * 0.38, height: size * 0.38 }}
        />
      )}
    </div>
  );
}