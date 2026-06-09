"""
Telegram bot handlers for Pepe Pizza Bot.

This module contains all the command handlers for the Telegram bot,
including the /p command for fetching pizza cards.
"""

import logging
from typing import List, Optional

from telegram import Update
from telegram.ext import ContextTypes, CommandHandler, Application
from telegram.constants import ParseMode

from config import DEFAULT_ARTIST, DEFAULT_SERIES, ERROR_MESSAGES, SUCCESS_MESSAGES
from bot.assets import asset_manager
from bot.tokenscan import get_asset_card_data, AssetData

# Configure logging
logger = logging.getLogger(__name__)


class PizzaBotHandlers:
    """Handler class for all Telegram bot commands."""
    
    def __init__(self) -> None:
        """Initialize the pizza bot handlers."""
        self.asset_manager = asset_manager
        logger.info("PizzaBotHandlers initialized")
    
    async def start_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        """
        Handle /start command.
        
        Args:
            update (Update): Telegram update object.
            context (ContextTypes.DEFAULT_TYPE): Bot context.
        """
        user = update.effective_user
        logger.info(f"Start command from user: {user.id} ({user.username})")
        
        welcome_message = (
            f"🍕 Welcome to Pepe Pizza Bot, {user.first_name}!\n\n"
            f"Available commands:\n"
            f"• /p - Get a random pizza card\n"
            f"• /p <assetname> - Get a specific pizza card\n"
            f"• /help - Show this help message\n\n"
            f"I have {self.asset_manager.get_asset_count()} delicious pizza cards ready for you!"
        )
        
        await update.message.reply_text(welcome_message, parse_mode=ParseMode.MARKDOWN)
    
    async def help_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        """
        Handle /help command.
        
        Args:
            update (Update): Telegram update object.
            context (ContextTypes.DEFAULT_TYPE): Bot context.
        """
        user = update.effective_user
        logger.info(f"Help command from user: {user.id} ({user.username})")
        
        help_text = (
            "🍕 **Pepe Pizza Bot Help**\n\n"
            "**Commands:**\n"
            "• `/p` - Get a random pizza card\n"
            "• `/p <assetname>` - Get a specific pizza card\n"
            "• `/help` - Show this help message\n\n"
            "**Examples:**\n"
            "• `/p` - Random card\n"
            "• `/p RAREPIZZA` - Get RAREPIZZA card\n"
            "• `/p pepizza` - Get PEPIZZA card (case insensitive)\n\n"
            f"**Available Cards:** {self.asset_manager.get_asset_count()} total\n"
            "Use `/p` without arguments to discover new cards!"
        )
        
        await update.message.reply_text(help_text, parse_mode=ParseMode.MARKDOWN)
    
    async def pizza_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        """
        Handle /p command for getting pizza cards.
        
        Args:
            update (Update): Telegram update object.
            context (ContextTypes.DEFAULT_TYPE): Bot context.
        """
        user = update.effective_user
        logger.info(f"Pizza command from user: {user.id} ({user.username})")
        
        # Send typing indicator
        await context.bot.send_chat_action(chat_id=update.effective_chat.id, action="typing")
        
        # Parse arguments
        args = context.args
        
        try:
            if not args:
                # Random card request
                await self._handle_random_card(update, context)
            else:
                # Specific card request
                asset_name = " ".join(args).strip()
                await self._handle_specific_card(update, context, asset_name)
                
        except Exception as e:
            logger.error(f"Error in pizza command: {e}")
            await update.message.reply_text(
                ERROR_MESSAGES["api_error"],
                parse_mode=ParseMode.MARKDOWN
            )
    
    async def _handle_random_card(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        """
        Handle random card request.
        
        Args:
            update (Update): Telegram update object.
            context (ContextTypes.DEFAULT_TYPE): Bot context.
        """
        try:
            # Get random asset
            random_asset = self.asset_manager.get_random_asset()
            logger.info(f"Selected random asset: {random_asset}")
            
            # Fetch asset data
            asset_data, error_msg = await get_asset_card_data(random_asset)
            
            if error_msg:
                await update.message.reply_text(error_msg, parse_mode=ParseMode.MARKDOWN)
                return
            
            if asset_data:
                await self._send_card_message(update, context, asset_data, is_random=True)
            else:
                await update.message.reply_text(
                    ERROR_MESSAGES["asset_not_found"],
                    parse_mode=ParseMode.MARKDOWN
                )
                
        except Exception as e:
            logger.error(f"Error handling random card: {e}")
            await update.message.reply_text(
                ERROR_MESSAGES["api_error"],
                parse_mode=ParseMode.MARKDOWN
            )
    
    async def _handle_specific_card(self, update: Update, context: ContextTypes.DEFAULT_TYPE, asset_name: str) -> None:
        """
        Handle specific card request.
        
        Args:
            update (Update): Telegram update object.
            context (ContextTypes.DEFAULT_TYPE): Bot context.
            asset_name (str): Requested asset name.
        """
        # Normalize asset name
        normalized_asset = self.asset_manager.normalize_asset_name(asset_name)
        
        # Check if asset exists in our list
        if not self.asset_manager.is_valid_asset(normalized_asset):
            logger.info(f"Invalid asset requested: {asset_name}")
            
            # Suggest similar assets
            similar_assets = self.asset_manager.search_assets(asset_name)
            
            error_msg = ERROR_MESSAGES["asset_not_found"]
            if similar_assets:
                error_msg += f"\n\n🤔 Did you mean: {', '.join(similar_assets[:3])}?"
            
            await update.message.reply_text(error_msg, parse_mode=ParseMode.MARKDOWN)
            return
        
        try:
            # Fetch asset data
            asset_data, error_msg = await get_asset_card_data(normalized_asset)
            
            if error_msg:
                await update.message.reply_text(error_msg, parse_mode=ParseMode.MARKDOWN)
                return
            
            if asset_data:
                await self._send_card_message(update, context, asset_data, is_random=False)
            else:
                await update.message.reply_text(
                    ERROR_MESSAGES["asset_not_found"],
                    parse_mode=ParseMode.MARKDOWN
                )
                
        except Exception as e:
            logger.error(f"Error handling specific card {asset_name}: {e}")
            await update.message.reply_text(
                ERROR_MESSAGES["api_error"],
                parse_mode=ParseMode.MARKDOWN
            )
    
    async def _send_card_message(
        self, 
        update: Update, 
        context: ContextTypes.DEFAULT_TYPE, 
        asset_data: AssetData,
        is_random: bool = False
    ) -> None:
        """
        Send formatted card message to user.
        
        Args:
            update (Update): Telegram update object.
            context (ContextTypes.DEFAULT_TYPE): Bot context.
            asset_data (AssetData): Asset data to format.
            is_random (bool): Whether this was a random card request.
        """
        try:
            # Format card message
            card_text = self._format_card_message(asset_data, is_random)
            
            # Send image if available
            if asset_data.image_url:
                try:
                    await context.bot.send_photo(
                        chat_id=update.effective_chat.id,
                        photo=asset_data.image_url,
                        caption=card_text,
                        parse_mode=ParseMode.MARKDOWN
                    )
                    logger.info(f"Sent card with image: {asset_data.asset}")
                    return
                    
                except Exception as e:
                    logger.warning(f"Failed to send image for {asset_data.asset}: {e}")
                    # Fall back to text-only message
            
            # Send text-only message if no image or image failed
            await update.message.reply_text(card_text, parse_mode=ParseMode.MARKDOWN)
            logger.info(f"Sent card text: {asset_data.asset}")
            
        except Exception as e:
            logger.error(f"Error sending card message: {e}")
            await update.message.reply_text(
                ERROR_MESSAGES["api_error"],
                parse_mode=ParseMode.MARKDOWN
            )
    
    def _format_card_message(self, asset_data: AssetData, is_random: bool = False) -> str:
        """
        Format asset data into a card message combining hardcoded metadata with tokenscan data.
        
        Args:
            asset_data (AssetData): Asset data from tokenscan.
            is_random (bool): Whether this was a random card request.
            
        Returns:
            str: Formatted card message.
        """
        # Header message - use consistent text for uniform media display size
        header = SUCCESS_MESSAGES["card_found"]
        
        # Card details with hyperlink to tokenscan
        card_name = f"**[{asset_data.asset}](https://tokenscan.io/asset/{asset_data.asset})**"
        
        # Get hardcoded metadata for this asset
        hardcoded_metadata = self.asset_manager.get_asset_metadata(asset_data.asset)
        
        if hardcoded_metadata:
            # Use hardcoded data for card number, series, and artist
            card_number = hardcoded_metadata["card_number"]
            series = hardcoded_metadata["series"]
            artist_name = hardcoded_metadata["artist"]
        else:
            # Fallback to defaults (shouldn't happen with current asset list)
            card_number = 1
            series = DEFAULT_SERIES
            artist_name = DEFAULT_ARTIST
        
        # Card info on one line as requested
        card_info = f"Card {card_number}, {series}"
        
        # Artist info
        artist_info = f"Artist: {artist_name}"
        
        # Issuance (supply from tokenscan)
        try:
            supply_float = float(asset_data.supply)
            if supply_float == int(supply_float):
                issuance = f"Issuance: {int(supply_float):,}"
            else:
                issuance = f"Issuance: {supply_float:,.8f}".rstrip('0').rstrip('.')
        except (ValueError, TypeError):
            issuance = f"Issuance: {asset_data.supply}"
        
        # Combine all parts
        message_parts = [
            header,
            "",  # Empty line
            card_name,
            card_info,
            artist_info,
            issuance
        ]
        
        return "\n".join(message_parts)
    
    def get_handlers(self) -> List[CommandHandler]:
        """
        Get list of command handlers for the bot.
        
        Returns:
            List[CommandHandler]: List of command handlers.
        """
        return [
            CommandHandler("start", self.start_command),
            CommandHandler("help", self.help_command),
            CommandHandler("p", self.pizza_command),
        ]


# Global handlers instance
pizza_handlers = PizzaBotHandlers()