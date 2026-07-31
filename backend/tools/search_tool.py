"""Search các tin nhắn có sẵn trong Discord server."""

from __future__ import annotations

import re
import time
from collections import Counter
from typing import Any

import discord

from config.settings import (
    DISCORD_SEARCH_MAX_CHANNELS,
    DISCORD_SEARCH_MESSAGES_PER_CHANNEL,
    TOP_K_RESULTS,
)
from tools.base import BaseTool, ToolResult
from utils.logger import setup_logger

logger = setup_logger(__name__)

# Các từ quá phổ biến không giúp phân biệt kết quả. Danh sách nhỏ này cũng giữ
# nguyên các từ có dấu để phù hợp với nội dung tiếng Việt trên server.
_STOP_WORDS = {
    "ai", "bạn", "các", "cho", "có", "của", "gì", "khi", "là", "mình",
    "nào", "những", "ở", "theo", "thì", "và", "về", "với", "để",
}


class SearchTool(BaseTool):
    """Tìm trực tiếp trong lịch sử tin nhắn của Discord guild hiện tại.

    Discord không có endpoint tìm kiếm tin nhắn dành cho bot account. Vì vậy
    tool đọc lịch sử các text channel mà bot có quyền xem, sau đó xếp hạng cục
    bộ theo các từ trong câu hỏi. Không có dữ liệu Discord nào được ghi vào DB.
    """

    name = "search"
    description = "Tìm thông tin mới nhất trong các kênh Discord của server hiện tại"

    def __init__(
        self,
        bot: discord.Client,
        *,
        max_channels: int = DISCORD_SEARCH_MAX_CHANNELS,
        messages_per_channel: int = DISCORD_SEARCH_MESSAGES_PER_CHANNEL,
        top_k: int = TOP_K_RESULTS,
    ):
        self.bot = bot
        self.max_channels = max_channels
        self.messages_per_channel = messages_per_channel
        self.top_k = top_k

    async def execute(self, query: str, context: dict | None = None) -> ToolResult:
        """Tìm trong các kênh text có thể đọc của một Discord server.

        ``context`` phải có ``guild_id`` (được handler lấy từ tin nhắn đang
        mention bot). Có thể thêm ``channel_id`` để ưu tiên kênh hiện tại.
        """
        context = context or {}
        guild_id = context.get("guild_id")
        if not guild_id:
            logger.warning("Discord search thiếu guild_id.")
            return ToolResult(content="", sources=[], confidence=0.0)

        guild = self.bot.get_guild(int(guild_id))
        if guild is None:
            logger.warning("Không tìm thấy guild %s trong bot cache.", guild_id)
            return ToolResult(content="", sources=[], confidence=0.0)

        query_terms = self._terms(query)
        if not query_terms:
            logger.info("Discord search bỏ qua: câu hỏi không có từ khóa hợp lệ.")
            return ToolResult(content="", sources=[], confidence=0.0)

        started_at = time.perf_counter()
        matches: list[tuple[float, discord.Message]] = []
        channels = self._readable_channels(guild, context.get("channel_id"))
        channels_to_search = channels[: self.max_channels]
        total_messages_scanned = 0

        logger.info(
            "Discord search bắt đầu | guild=%s | channels=%d/%d | message_limit=%d | top_k=%d",
            guild.id,
            len(channels_to_search),
            len(channels),
            self.messages_per_channel,
            self.top_k,
        )

        for channel in channels_to_search:
            channel_messages_scanned = 0
            channel_matches = 0
            try:
                async for message in channel.history(limit=self.messages_per_channel):
                    channel_messages_scanned += 1
                    if not message.content or message.author.bot:
                        continue
                    score = self._score(query_terms, message.content)
                    if score > 0:
                        matches.append((score, message))
                        channel_matches += 1
                total_messages_scanned += channel_messages_scanned
                logger.info(
                    "Discord search đã quét | channel=#%s (%s) | messages=%d | matches=%d",
                    channel.name,
                    channel.id,
                    channel_messages_scanned,
                    channel_matches,
                )
            except discord.Forbidden:
                # Một kênh bị hạn chế không được làm hỏng toàn bộ truy vấn.
                logger.info("Discord search bỏ qua #%s: không có quyền đọc lịch sử.", channel.name)
            except discord.HTTPException as error:
                logger.warning("Không đọc được lịch sử #%s: %s", channel.name, error)

        if not matches:
            logger.info(
                "Discord search hoàn tất | scanned=%d | matches=0 | duration=%.2fs",
                total_messages_scanned,
                time.perf_counter() - started_at,
            )
            return ToolResult(content="", sources=[], confidence=0.0)

        matches.sort(key=lambda item: (item[0], item[1].created_at), reverse=True)
        selected = matches[: self.top_k]
        content = "\n\n".join(self._format_message(message) for _, message in selected)
        sources = [f"#{message.channel.name}: {message.jump_url}" for _, message in selected]
        confidence = min(1.0, selected[0][0] / max(1, len(query_terms)))
        logger.info(
            "Discord search hoàn tất | scanned=%d | matches=%d | selected=%d | confidence=%.2f | duration=%.2fs",
            total_messages_scanned,
            len(matches),
            len(selected),
            confidence,
            time.perf_counter() - started_at,
        )
        for score, message in selected:
            logger.info(
                "Discord search result | channel=#%s | message_id=%s | score=%.2f | url=%s",
                message.channel.name,
                message.id,
                score,
                message.jump_url,
            )

        return ToolResult(
            content=content,
            sources=sources,
            confidence=confidence,
            metadata={"guild_id": guild.id, "messages_found": len(matches)},
        )

    def _readable_channels(self, guild: discord.Guild, current_channel_id: Any) -> list[discord.TextChannel]:
        """Đưa kênh hiện tại lên đầu và chỉ giữ kênh bot có quyền đọc history."""
        me = guild.me
        channels = [
            channel for channel in guild.text_channels
            if me is not None and channel.permissions_for(me).read_message_history
            and channel.permissions_for(me).view_channel
        ]
        current_channel_id = str(current_channel_id) if current_channel_id is not None else ""
        return sorted(channels, key=lambda channel: str(channel.id) != current_channel_id)

    @staticmethod
    def _terms(text: str) -> set[str]:
        return {
            term for term in re.findall(r"[\wÀ-ỹ]+", text.lower())
            if len(term) > 1 and term not in _STOP_WORDS
        }

    def _score(self, query_terms: set[str], content: str) -> float:
        message_terms = self._terms(content)
        overlap = query_terms & message_terms
        if not overlap:
            return 0.0

        # Cụm từ lặp lại là tín hiệu yếu, còn số từ trùng là tín hiệu chính.
        frequencies = Counter(re.findall(r"[\wÀ-ỹ]+", content.lower()))
        return float(len(overlap)) + sum(min(frequencies[term] - 1, 2) * 0.1 for term in overlap)

    @staticmethod
    def _format_message(message: discord.Message) -> str:
        timestamp = message.created_at.strftime("%Y-%m-%d %H:%M UTC")
        return f"[#{message.channel.name} | {timestamp} | {message.jump_url}]\n{message.content}"
