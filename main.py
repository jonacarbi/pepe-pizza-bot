"""
Main entry point for Pepe Pizza Bot.

This module initializes and runs the Telegram bot with all configured handlers.
"""

import asyncio
import logging
import sys
from typing import NoReturn

from telegram.ext import Application

from config import TELEGRAM_BOT_TOKEN, LOG_LEVEL, LOG_FORMAT, BOT_USERNAME
from bot.handlers import pizza_handlers


def setup_logging() -> None:
    """Configure logging for the application."""
    logging.basicConfig(
        level=getattr(logging, LOG_LEVEL),
        format=LOG_FORMAT,
        handlers=[
            logging.StreamHandler(sys.stdout),
            logging.FileHandler("bot.log", encoding='utf-8')
        ]
    )
    
    # Set specific loggers
    logging.getLogger("httpx").setLevel(logging.WARNING)
    logging.getLogger("telegram").setLevel(logging.INFO)
    

class PepePizzaBot:
    """Main bot class that manages the Telegram bot application."""
    
    def __init__(self, token: str) -> None:
        """
        Initialize the Pepe Pizza Bot.
        
        Args:
            token (str): Telegram bot token.
        """
        self.token = token
        self.application = None
        self.logger = logging.getLogger(__name__)
        
    async def initialize(self) -> None:
        """Initialize the bot application and handlers."""
        try:
            # Create application
            self.application = Application.builder().token(self.token).build()
            
            # Add handlers
            handlers = pizza_handlers.get_handlers()
            for handler in handlers:
                self.application.add_handler(handler)
                self.logger.info(f"Added handler: {handler}")
            
            # Initialize application
            await self.application.initialize()
            self.logger.info("Bot application initialized successfully")
            
        except Exception as e:
            self.logger.error(f"Failed to initialize bot: {e}")
            raise
    
    async def start(self) -> None:
        """Start the bot."""
        try:
            if not self.application:
                await self.initialize()
            
            # Start the application
            await self.application.start()
            self.logger.info("Bot application started")
            
            # Start polling
            await self.application.updater.start_polling()
            self.logger.info(f"Bot {BOT_USERNAME} is now polling for updates...")
            
        except Exception as e:
            self.logger.error(f"Failed to start bot: {e}")
            raise
    
    async def stop(self) -> None:
        """Stop the bot gracefully."""
        try:
            if self.application:
                # Stop polling
                await self.application.updater.stop()
                self.logger.info("Stopped polling")
                
                # Stop application
                await self.application.stop()
                self.logger.info("Application stopped")
                
                # Shutdown
                await self.application.shutdown()
                self.logger.info("Application shutdown complete")
                
        except Exception as e:
            self.logger.error(f"Error during bot shutdown: {e}")
    
    async def run(self) -> None:
        """Run the bot until interrupted."""
        try:
            await self.start()
            
            # Keep the bot running
            while True:
                await asyncio.sleep(1)
                
        except KeyboardInterrupt:
            self.logger.info("Received interrupt signal, shutting down...")
        except Exception as e:
            self.logger.error(f"Unexpected error: {e}")
        finally:
            await self.stop()
            self.logger.info("Bot shutdown complete")


async def main() -> None:
    """Main function to run the bot."""
    # Setup logging
    setup_logging()
    logger = logging.getLogger(__name__)
    
    # Check if token is provided
    if not TELEGRAM_BOT_TOKEN or TELEGRAM_BOT_TOKEN == "YOUR_BOT_TOKEN_HERE":
        logger.error("Please set TELEGRAM_BOT_TOKEN environment variable")
        logger.error("You can get a token from @BotFather on Telegram")
        sys.exit(1)
    
    # Log startup info
    logger.info("=" * 50)
    logger.info("🍕 Pepe Pizza Bot Starting Up")
    logger.info("=" * 50)
    logger.info(f"Bot Username: {BOT_USERNAME}")
    logger.info(f"Log Level: {LOG_LEVEL}")
    logger.info("=" * 50)
    
    # Create and run bot
    bot = PepePizzaBot(TELEGRAM_BOT_TOKEN)
    await bot.run()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n🍕 Pepe Pizza Bot stopped by user")
    except Exception as e:
        print(f"🚫 Fatal error: {e}")
        sys.exit(1)