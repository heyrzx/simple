import os
from pyrogram import Client, filters
from pyrogram.types import Message

API_ID = int(os.getenv("API_ID", "YOUR_API_ID"))
API_HASH = os.getenv("API_HASH", "YOUR_API_HASH")
BOT_TOKEN = os.getenv("BOT_TOKEN", "YOUR_BOT_TOKEN")

app = Client("my_bot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)


@app.on_message(filters.command("start"))
async def start(client: Client, message: Message):
    user = message.from_user
    mention = user.mention  # Pyrogram auto-formats the mention
    await message.reply_text(
        f"Hello, {mention}! 👋\nWelcome! I'm glad you're here."
    )


if __name__ == "__main__":
    print("Bot is running... Press Ctrl+C to stop.")
    app.run()
