# Discord API Wrapper for Python

[![PyPI version](https://badge.fury.io/py/pydiscord-wrapper.svg)](https://badge.fury.io/py/pydiscord-wrapper)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A lightweight, structured Python wrapper for Discord API (Webhook & REST). Designed for easy integration and scalability.

## FEATURES

- **Easy Webhook Integration**: Send messages, embeds, and files with minimal setup.
- **REST API Support**: Interact with Discord channels using Bot Tokens.
- **Rich Embed Builder**: Chainable methods for building beautiful embeds.
- **Resilient**: Automatic rate limit handling with exponential backoff.
- **Type Typed**: Fully typed for better development experience.

## INSTALLATION

```bash
pip install pydiscord-wrapper
```

(Note: Need to publish to PyPI first. For local usage: `pip install .`)

## USAGE

### 1. Webhooks

```python
from pydiscord import WebhookClient, Embed

# Initialize from environment variable DISCORD_WEBHOOK_URL
client = WebhookClient.from_env()

# Create an embed
embed = Embed() \
    .set_title("Hello World") \
    .set_description("This is a test embed") \
    .set_color(0x00ff00)

# Send message
client.send(content="Wake up, Neo...", embeds=[embed])
```

### 2. Bot Client (REST API)

```python
from pydiscord import DiscordClient

client = DiscordClient("YOUR_BOT_TOKEN")

client.send_message(
    channel_id="1234567890", 
    content="Hello from Bot!"
)
```

## CONFIGURATION

Create a `.env` file in your project root:

```env
DISCORD_WEBHOOK_URL=your_webhook_url_here
DISCORD_BOT_TOKEN=your_bot_token_here
```

## DEVELOPMENT

1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Run tests: `pytest`

## LICENSE

MIT
