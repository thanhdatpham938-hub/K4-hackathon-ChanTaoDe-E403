// Store nhỏ ngoài React cho dữ liệu kênh mock (thông báo / tài liệu / tin nhắn
// chat) cần sống qua nhiều route (thay vì useState cục bộ, mất khi rời trang),
// cần đọc được từ nơi khác khi gọi AI Agent (xem src/lib/agent-api.ts), và
// cần sống sót qua F5 (lưu localStorage).
//
// SSR-safe: `items` luôn khởi tạo bằng `seed` (giống lúc render trên server),
// việc đọc localStorage chỉ chạy khi gọi `hydrate()` — component gọi hàm này
// trong useEffect (chỉ chạy phía client, sau khi hydrate xong) để tránh lệch
// nội dung server/client.
export function createChannelStore<T>(seed: T[], storageKey?: string) {
  let items = seed;
  const listeners = new Set<() => void>();

  const persist = () => {
    if (!storageKey || typeof window === "undefined") return;
    try {
      window.localStorage.setItem(storageKey, JSON.stringify(items));
    } catch {
      // Bỏ qua lỗi quota/storage bị chặn — không critical cho 1 bản demo.
    }
  };

  return {
    getItems: () => items,
    addItem: (item: T) => {
      items = [...items, item];
      persist();
      listeners.forEach((listener) => listener());
    },
    subscribe: (listener: () => void) => {
      listeners.add(listener);
      return () => listeners.delete(listener);
    },
    hydrate: () => {
      if (!storageKey || typeof window === "undefined") return;
      try {
        const raw = window.localStorage.getItem(storageKey);
        if (!raw) return;
        const saved = JSON.parse(raw) as T[];
        if (Array.isArray(saved) && saved.length > 0) {
          items = saved;
          listeners.forEach((listener) => listener());
        }
      } catch {
        // localStorage hỏng/không parse được — giữ nguyên seed.
      }
    },
  };
}
