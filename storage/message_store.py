"""
🗄️ Message Store — SQLite lưu MỌI tin nhắn Discord.

Đây là "Full Text + Metadata" trong sơ đồ kiến trúc: mọi tin nhắn đều được lưu
ở đây (kể cả tin không đáng embed), nên /tool_search có thể tìm được cả những
kênh không chính thức. Chỉ tập con "đáng giá" mới đi tiếp sang ChromaDB
(xem rag/message_filter.py + rag/message_indexer.py).

Dùng sqlite3 của stdlib — không thêm dependency.

Cách dùng:
    store = MessageStore("data/messages.db")
    store.add_message(message_id="123", channel="thông-báo", author="Admin",
                      timestamp="2026-07-31T10:00:00", content="...")
    results = store.keyword_search("lịch workshop")
"""

import os
import re
import sqlite3
import threading

from utils.logger import setup_logger

logger = setup_logger(__name__)

_SCHEMA = """
CREATE TABLE IF NOT EXISTS messages (
    message_id TEXT PRIMARY KEY,
    channel    TEXT NOT NULL,
    author     TEXT NOT NULL,
    timestamp  TEXT NOT NULL,
    content    TEXT NOT NULL,
    reply_to   TEXT NOT NULL DEFAULT '',
    edited     INTEGER NOT NULL DEFAULT 0,
    embedded   INTEGER NOT NULL DEFAULT 0
);
CREATE INDEX IF NOT EXISTS idx_messages_channel ON messages(channel);
CREATE INDEX IF NOT EXISTS idx_messages_timestamp ON messages(timestamp);
"""


class MessageStore:
    """Kho tin nhắn dạng SQLite (full text + metadata)."""

    def __init__(self, db_path: str):
        self.db_path = db_path
        parent = os.path.dirname(db_path)
        if parent:
            os.makedirs(parent, exist_ok=True)

        # check_same_thread=False vì asyncio.to_thread có thể gọi từ thread khác;
        # _lock đảm bảo chỉ 1 thread dùng connection tại một thời điểm.
        self._conn = sqlite3.connect(db_path, check_same_thread=False)
        self._conn.row_factory = sqlite3.Row
        self._lock = threading.Lock()

        with self._lock:
            # WAL: bot (ghi) và web API (đọc) là 2 tiến trình khác nhau cùng mở
            # file DB này — WAL cho phép đọc song song với ghi.
            self._conn.execute("PRAGMA journal_mode=WAL")
            self._conn.executescript(_SCHEMA)
            self._conn.commit()

    def add_message(
        self,
        message_id: str,
        channel: str,
        author: str,
        timestamp: str,
        content: str,
        reply_to: str = "",
        edited: bool = False,
        embedded: bool = False,
    ) -> bool:
        """Lưu 1 tin nhắn. Trả False nếu message_id đã tồn tại (idempotent —
        an toàn khi backfill chạy lại nhiều lần)."""
        with self._lock:
            try:
                cursor = self._conn.execute(
                    """
                    INSERT OR IGNORE INTO messages
                        (message_id, channel, author, timestamp, content, reply_to, edited, embedded)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        str(message_id),
                        channel,
                        author,
                        timestamp,
                        content,
                        reply_to or "",
                        int(edited),
                        int(embedded),
                    ),
                )
                self._conn.commit()
                return cursor.rowcount > 0
            except sqlite3.Error as error:
                logger.error(f"Lỗi khi lưu tin nhắn {message_id}: {error}")
                return False

    def mark_embedded(self, message_id: str) -> None:
        """Đánh dấu tin đã được đưa vào vector store."""
        with self._lock:
            try:
                self._conn.execute(
                    "UPDATE messages SET embedded = 1 WHERE message_id = ?", (str(message_id),)
                )
                self._conn.commit()
            except sqlite3.Error as error:
                logger.error(f"Lỗi khi đánh dấu embedded cho {message_id}: {error}")

    def keyword_search(self, query: str, channel: str | None = None, limit: int = 5) -> list[dict]:
        """Tìm theo từ khoá trên MỌI kênh (nguồn cho /tool_search).

        Xếp hạng đơn giản: số từ khoá khớp giảm dần, sau đó mới nhất trước.
        """
        terms = self._terms(query)
        if not terms:
            return []

        sql = "SELECT * FROM messages"
        params: list = []
        if channel:
            sql += " WHERE channel = ?"
            params.append(channel)

        with self._lock:
            try:
                rows = self._conn.execute(sql, params).fetchall()
            except sqlite3.Error as error:
                logger.error(f"Lỗi khi tìm kiếm từ khoá: {error}")
                return []

        query_terms = set(terms)
        scored = []
        for row in rows:
            # So khớp theo TỪ chứ không phải chuỗi con — nếu dùng `in` thì "tu"
            # sẽ khớp nhầm bên trong "tuan", gây nhiễu kết quả /tool_search.
            matched = len(query_terms & set(self._terms(row["content"])))
            if matched:
                scored.append((matched, row["timestamp"], dict(row)))

        scored.sort(key=lambda item: (item[0], item[1]), reverse=True)
        return [item[2] for item in scored[:limit]]

    def count(self) -> int:
        with self._lock:
            try:
                return self._conn.execute("SELECT COUNT(*) FROM messages").fetchone()[0]
            except sqlite3.Error as error:
                logger.error(f"Lỗi khi đếm tin nhắn: {error}")
                return 0

    @staticmethod
    def _terms(text: str) -> list[str]:
        """Tách từ khoá — giữ ký tự có dấu tiếng Việt, bỏ từ 1 ký tự."""
        return [term for term in re.findall(r"[\wÀ-ỹ]+", text.lower()) if len(term) > 1]
