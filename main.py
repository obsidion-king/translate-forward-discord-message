import discord
import requests
from deep_translator import GoogleTranslator
import os
import logging

# ── Logging setup ─────────────────────────────────────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)
log = logging.getLogger(__name__)

# ── Config (loaded from environment variables) ────────────────────────────────
DISCORD_TOKEN      = os.environ["DISCORD_TOKEN"]        # Your Discord account token
SOURCE_CHANNEL_ID  = int(os.environ["SOURCE_CHANNEL_ID"])  # Russian job server channel ID
WEBHOOK_URL        = os.environ["WEBHOOK_URL"]          # Your server's webhook URL

# ── Self-bot client ───────────────────────────────────────────────────────────
client = discord.Client()

def translate(text: str) -> str:
    """Translate Russian text to English using Google Translate (free)."""
    try:
        translated = GoogleTranslator(source="ru", target="en").translate(text)
        return translated or text
    except Exception as e:
        log.warning(f"Translation failed: {e}")
        return text  # Fall back to original text if translation fails

def post_to_webhook(original: str, translated: str, author: str, avatar_url: str):
    """Send the translated message to your Discord server via webhook."""
    embed = {
        "title": "📨 New Update (Auto-translated)",
        "color": 0x5865F2,  # Discord blurple
        "fields": [
            {
                "name": "🇷🇺 Original (Russian)",
                "value": original[:1024] or "*(empty)*",
                "inline": False
            },
            {
                "name": "🇬🇧 Translated (English)",
                "value": translated[:1024] or "*(empty)*",
                "inline": False
            }
        ],
        "footer": {"text": f"Sent by {author}"}
    }

    payload = {
        "username": author,
        "avatar_url": avatar_url,
        "embeds": [embed]
    }

    response = requests.post(WEBHOOK_URL, json=payload)
    if response.status_code in (200, 204):
        log.info(f"✅ Forwarded message from {author}")
    else:
        log.error(f"❌ Webhook failed: {response.status_code} — {response.text}")

@client.event
async def on_ready():
    log.info(f"✅ Logged in as {client.user} — Watching channel ID {SOURCE_CHANNEL_ID}")

@client.event
async def on_message(message: discord.Message):
    # Only process messages from the target source channel
    if message.channel.id != SOURCE_CHANNEL_ID:
        return

    # Skip empty messages (e.g. image-only posts)
    if not message.content:
        log.info("Skipped a message with no text content.")
        return

    log.info(f"New message from {message.author}: {message.content[:60]}...")

    # Translate
    translated = translate(message.content)

    # Get author info
    author_name = str(message.author.display_name)
    avatar = str(message.author.display_avatar.url) if message.author.display_avatar else ""

    # Forward to your server
    post_to_webhook(
        original=message.content,
        translated=translated,
        author=author_name,
        avatar_url=avatar
    )

# ── Run ───────────────────────────────────────────────────────────────────────
client.run(DISCORD_TOKEN)
