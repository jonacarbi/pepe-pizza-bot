# 🍕 Pepe Pizza Bot

A professional Telegram bot for fetching and displaying Pepe Pizza trading card assets using the tokenscan.io API.

## Features

- **Random Card**: Get a random pizza card with `/p`
- **Specific Card**: Get a specific card with `/p <assetname>`
- **Dynamic Data**: Real-time asset data from tokenscan.io
- **Rich Cards**: Display card images, issuance data, and metadata
- **Error Handling**: Graceful handling of API failures and missing assets
- **Professional Code**: Type hints, logging, modular structure

## Supported Assets

The bot currently supports 35 pizza card assets:

```
RAREPIZZA, PIZZAGUMP, LORDKEKPZ, YUMMYPIZZA, PEPEZZAIOLO, HOMERPIZZA,
PEPIZZA, PIZZALOVE, PEPAPIZZA, BIGSLICE, PIZZAONMUSK, PEPIZZOVEN,
PIZZADREAMS, PIZZAMAN, PIZZAGENIE, PEPESPIZZA, PIZZAGANGSTA, PIZZAMACHINE,
HOMEPIZZA, LISAPIZZA, PIZZANGELO, PEPERONIPIZA, BABYPIZZA, KANEPIZZA,
MARTABAK, PIZZATLAS, MARGHERIPEPE, BLANKPIZZA, PEPEPIZZART, WILDPEPIZZA,
ELONPIZZA, JDOGPIZZA, FRESHPIZZA, SIMBUTPEZZA, HOTNREADY
```

## Quick Setup

### 1. Prerequisites

- Python 3.10 or higher
- A Telegram Bot Token (get one from [@BotFather](https://t.me/botfather))

### 2. Installation

```bash
# Clone or download the project
cd "Pepe Pizza Bot"

# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Configuration

Set your Telegram bot token:

```bash
# Option 1: Environment variable (recommended)
export TELEGRAM_BOT_TOKEN="your_bot_token_here"

# Option 2: Edit config.py directly
# Replace YOUR_BOT_TOKEN_HERE with your actual token
```

### 4. Run the Bot

```bash
python main.py
```

You should see:
```
🍕 Pepe Pizza Bot Starting Up
Bot Username: PepePizzaBot
Bot is now polling for updates...
```

## Usage

### Commands

- `/start` - Welcome message and bot introduction
- `/help` - Show available commands and usage examples
- `/p` - Get a random pizza card
- `/p <assetname>` - Get a specific pizza card

### Examples

```
/p                    # Random card
/p RAREPIZZA         # Get RAREPIZZA card
/p pepizza           # Case insensitive
```

## Card Format

When you request a card, the bot combines hardcoded metadata with live tokenscan data:

```
🍕 Here's your pizza card!

[CARD IMAGE from tokenscan]

**ASSETNAME**
Card X, Series Y
Artist: [Artist Name]
Issuance: [Live Supply from tokenscan]
```

**Data Sources:**
- **Hardcoded**: Artist name, card number, series (never change)
- **Tokenscan API**: Supply/issuance (can change due to burns), image URL

This hybrid approach ensures accurate artist attribution while providing real-time supply data.

## Project Structure

```
Pepe Pizza Bot/
├── main.py              # Bot entry point
├── config.py            # Configuration and constants
├── requirements.txt     # Python dependencies
├── bot.log             # Log file (created when running)
├── bot/
│   ├── __init__.py     # Package initialization
│   ├── handlers.py     # Telegram command handlers
│   ├── assets.py       # Asset management
│   └── tokenscan.py    # API integration
└── README.md           # This file
```

## Configuration Options

Edit `config.py` to customize:

- `ARTIST_NAME`: Artist name shown on cards
- `DEFAULT_SERIES`: Default series name
- `REQUEST_TIMEOUT`: API request timeout
- `MAX_RETRIES`: Number of API retry attempts
- `LOG_LEVEL`: Logging verbosity

## Adding New Assets

To add new pizza card assets:

1. **Programmatically**:
   ```python
   from bot.assets import asset_manager
   asset_manager.add_asset("NEWPIZZACARD")
   ```

2. **Edit the list**: Add to `PIZZA_ASSETS` in `bot/assets.py`

## API Integration

The bot uses a hybrid approach combining hardcoded metadata with tokenscan.io:

1. **Hardcoded Metadata**: Artist name, card number, series info (stored locally)
2. **Tokenscan API**: 
   - **Asset Info**: `GET https://tokenscan.io/api/asset/{asset}` for supply data
   - **Metadata**: Fetches JSON from the `description` URL for image
   - **Image**: Extracts `image_large` field from metadata

This ensures accurate artist attribution while providing real-time supply information.

## Error Handling

The bot gracefully handles:

- Invalid asset names (with suggestions)
- API timeouts and failures
- Missing images or metadata
- Network connectivity issues
- Malformed API responses

## Development

### Code Quality

- **Type Hints**: Full typing support with Python 3.10+
- **PEP8**: Code formatted with Black
- **Logging**: Comprehensive logging instead of print statements
- **Async/Await**: Fully async for better performance
- **Modular**: Clean separation of concerns

### Testing

```bash
# Install dev dependencies
pip install pytest pytest-asyncio

# Run tests (when implemented)
pytest
```

### Debugging

- Check `bot.log` for detailed logs
- Set `LOG_LEVEL = "DEBUG"` in config.py for verbose output
- Use `/help` command to verify bot is responding

## Troubleshooting

### Common Issues

1. **"Please set TELEGRAM_BOT_TOKEN"**
   - Get token from [@BotFather](https://t.me/botfather)
   - Set environment variable or edit config.py

2. **Import errors**
   - Run `pip install -r requirements.txt`
   - Ensure you're in the correct virtual environment

3. **API timeouts**
   - Check internet connection
   - tokenscan.io may be temporarily unavailable
   - Increase `REQUEST_TIMEOUT` in config.py

4. **Bot not responding**
   - Check bot.log for errors
   - Verify bot token is correct
   - Ensure bot is not blocked in Telegram

### Support

For issues:
1. Check the logs in `bot.log`
2. Verify your bot token is correct
3. Test with `/help` command first
4. Check if tokenscan.io is accessible

## License

This project is created for educational and personal use. Make sure to comply with Telegram's Bot API terms of service and tokenscan.io's usage policies.

---

**Happy Pizza Card Hunting!** 🍕