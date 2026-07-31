import logging
import discord
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from agent.controller import AgentResponse, AgentController

logger = logging.getLogger(__name__)

_agent_controller = None

def set_agent_controller(controller: Any):
    """
    Inject the agent controller.
    """
    global _agent_controller
    _agent_controller = controller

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
