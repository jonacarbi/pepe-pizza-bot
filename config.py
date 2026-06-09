"""
Configuration file for Pepe Pizza Bot.

This module contains all configuration constants and settings for the bot.
"""

import os
from typing import Dict, Any
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Telegram Bot Configuration
TELEGRAM_BOT_TOKEN: str = os.getenv("TELEGRAM_BOT_TOKEN", "YOUR_BOT_TOKEN_HERE")

# Card Information Constants
# Note: Individual artist names are now stored in hardcoded metadata per asset
DEFAULT_ARTIST: str = "Unknown Artist"  # Fallback only
DEFAULT_SERIES: str = "Series 1"

# API Configuration
TOKENSCAN_BASE_URL: str = "https://tokenscan.io/api/asset"
REQUEST_TIMEOUT: int = 30  # seconds

# Bot Configuration
BOT_USERNAME: str = "PepePizzaBot"
MAX_RETRIES: int = 3

# Logging Configuration
LOG_LEVEL: str = "INFO"
LOG_FORMAT: str = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"

# Error Messages
ERROR_MESSAGES: Dict[str, str] = {
    "asset_not_found": "🍕 Sorry, I couldn't find that pizza card! Try one of the available cards or use /p for a random one.",
    "api_error": "🚫 Oops! I'm having trouble fetching card data right now. Please try again later.",
    "invalid_format": "🤔 Invalid command format. Use /p for a random card or /p <assetname> for a specific card.",
    "network_error": "🌐 Network error occurred. Please check your connection and try again.",
    "metadata_error": "📊 Could not fetch card metadata. The card data might be incomplete."
}

# Success Messages
SUCCESS_MESSAGES: Dict[str, str] = {
    "card_found": "🍕 Here's your pizza card!",
    "random_card": "🎲 Random pizza card coming up!"
}