"""Telegram bot initialization and setup."""

from telegram.ext import Updater, CommandHandler, MessageHandler, Filters
import config
from bot.handlers import (
    start_command,
    help_command,
    ask_command,
    summarize_command,
    stats_command,
    handle_message,
    error_handler
)


class TelegramBot:
    """Telegram bot wrapper."""
    
    def __init__(self, token: str = config.TELEGRAM_BOT_TOKEN):
        """Initialize Telegram bot.
        
        Args:
            token: Telegram bot token
        """
        self.token = token
        self.updater = None
    
    def setup(self):
        """Set up bot handlers."""
        # Create updater
        self.updater = Updater(token=self.token, use_context=True)
        
        # Get dispatcher
        dispatcher = self.updater.dispatcher
        
        # Add command handlers
        dispatcher.add_handler(CommandHandler("start", start_command))
        dispatcher.add_handler(CommandHandler("help", help_command))
        dispatcher.add_handler(CommandHandler("ask", ask_command))
        dispatcher.add_handler(CommandHandler("summarize", summarize_command))
        dispatcher.add_handler(CommandHandler("stats", stats_command))
        
        # Add message handler for regular text
        dispatcher.add_handler(
            MessageHandler(Filters.text & ~Filters.command, handle_message)
        )
        
        # Add error handler
        dispatcher.add_error_handler(error_handler)
        
        print("Bot handlers registered")
    
    def run(self):
        """Run the bot."""
        if not self.updater:
            self.setup()
        
        print("Starting Telegram bot...")
        print("Press Ctrl+C to stop")
        
        # Start polling
        self.updater.start_polling()
        
        # Run until Ctrl+C
        self.updater.idle()
    
    def stop(self):
        """Stop the bot."""
        if self.updater:
            self.updater.stop()
            print("Bot stopped")


def create_bot() -> TelegramBot:
    """Create and configure Telegram bot.
    
    Returns:
        Configured TelegramBot instance
    """
    bot = TelegramBot()
    bot.setup()
    return bot
