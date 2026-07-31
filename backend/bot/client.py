import logging
import discord
from bot.handlers import handle_mention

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
        
    @bot.event
    async def on_message(message: discord.Message):
        if message.author == bot.user:
            return
            
        if bot.user.mentioned_in(message):
            try:
                await handle_mention(bot, message)
            except Exception as e:
                logger.error(f"Error handling mention: {e}")
