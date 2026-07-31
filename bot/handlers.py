import logging
import discord
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from agent.controller import AgentResponse, AgentController

logger = logging.getLogger(__name__)

_agent_controller = None
_message_indexer = None

def set_agent_controller(controller: Any):
    """
    Inject the agent controller.
    """
    global _agent_controller
    _agent_controller = controller

def set_message_indexer(indexer: Any):
    """
    Inject the message indexer — nguồn nạp tin duy nhất của hệ thống.
    """
    global _message_indexer
    _message_indexer = indexer

async def ingest_message(message: discord.Message):
    """
    Lưu mọi tin nhắn vào kho tri thức (SQLite + ChromaDB nếu đủ điều kiện).

    Chạy cho MỌI tin nhắn, không chỉ tin tag bot — đây là cách kho tri thức
    được nuôi lớn. Việc lọc tin nào đáng embed do rag/message_filter.py quyết định.

    Args:
        message: Tin nhắn Discord vừa nhận.
    """
    if _message_indexer is None or not message.content:
        return

    try:
        await _message_indexer.ingest(
            message_id=str(message.id),
            channel=getattr(message.channel, "name", str(message.channel.id)),
            author=message.author.display_name,
            content=message.content,
            timestamp=message.created_at.isoformat(),
            reply_to=str(message.reference.message_id) if message.reference else "",
            edited=message.edited_at is not None,
        )
    except Exception as e:
        # Nạp tin thất bại không được làm hỏng việc trả lời người dùng.
        logger.error(f"Error ingesting message {message.id}: {e}")

async def handle_mention(bot: discord.Client, message: discord.Message):
    """
    Handle a mention of the bot in a channel.

    Args:
        bot: The discord bot client.
        message: The discord message mentioning the bot.
    """
    try:
        if _agent_controller is None:
            await message.channel.send('Bot chưa sẵn sàng')
            return

        # Extract question by removing the bot mention
        question = message.content.replace(f'<@{bot.user.id}>', '').strip()
        if not question:
            return

        response = await _agent_controller.process(
            question,
            context={
                "guild_id": message.guild.id if message.guild else None,
                "channel_id": message.channel.id,
            },
        )

        await message.channel.send(response.answer)
    except Exception as e:
        logger.error(f"Error in handle_mention: {e}")
        await message.channel.send("Đã xảy ra lỗi khi xử lý yêu cầu.")
