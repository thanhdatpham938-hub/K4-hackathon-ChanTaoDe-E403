import logging
import discord

from bot.handlers import handle_mention, ingest_message
from config.settings import (
    DISCORD_SEARCH_MESSAGES_PER_CHANNEL,
    OFFICIAL_CHANNELS,
)

logger = logging.getLogger(__name__)

def create_bot() -> discord.Client:
    """
    Create and configure the Discord bot client.

    Returns:
        discord.Client: The configured Discord client.
    """
    intents = discord.Intents.default()
    intents.message_content = True

    bot = discord.Client(intents=intents)

    _register_events(bot)

    return bot

def _register_events(bot: discord.Client):
    """
    Register event handlers for the bot.
    """
    @bot.event
    async def on_ready():
        logger.info(f"Bot connected as {bot.user}")
        await _backfill_official_channels(bot)

    @bot.event
    async def on_message(message: discord.Message):
        if message.author == bot.user:
            return

        # Nạp MỌI tin nhắn vào kho tri thức trước — đây là nguồn nạp tin duy
        # nhất của hệ thống, không chỉ giới hạn ở tin có tag bot.
        await ingest_message(message)

        if bot.user.mentioned_in(message):
            try:
                await handle_mention(bot, message)
            except Exception as e:
                logger.error(f"Error handling mention: {e}")

async def _backfill_official_channels(bot: discord.Client):
    """
    Nạp lịch sử các kênh chính thức khi bot khởi động.

    Không có bước này thì bot chỉ biết những tin xuất hiện SAU khi bot bật, và
    web API (chỉ đọc chung kho) sẽ không có gì để trả lời ở lần chạy đầu.
    Các tin đã nạp trước đó bị bỏ qua nhờ dedupe theo message_id.
    """
    for guild in bot.guilds:
        for channel in guild.text_channels:
            if channel.name.lstrip("#").lower() not in OFFICIAL_CHANNELS:
                continue

            permissions = channel.permissions_for(guild.me) if guild.me else None
            if not permissions or not (permissions.view_channel and permissions.read_message_history):
                logger.info(f"Bỏ qua backfill #{channel.name}: không đủ quyền đọc.")
                continue

            try:
                count = 0
                async for message in channel.history(limit=DISCORD_SEARCH_MESSAGES_PER_CHANNEL):
                    if message.author.bot or not message.content:
                        continue
                    await ingest_message(message)
                    count += 1
                logger.info(f"Backfill #{channel.name}: đã duyệt {count} tin.")
            except discord.HTTPException as error:
                logger.warning(f"Không backfill được #{channel.name}: {error}")
