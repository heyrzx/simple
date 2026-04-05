# 🤖 Pyrogram Telegram Bot

A simple Telegram bot built with [Pyrogram](https://docs.pyrogram.org/) that greets and mentions users when they send `/start`.

---

## 📋 Requirements

- Python 3.8+
- A Telegram account
- Credentials from [my.telegram.org](https://my.telegram.org)
- A bot token from [@BotFather](https://t.me/BotFather)

---

## ⚙️ Setup

### 1. Clone or download the project

```bash
git clone https://github.com/your-username/pyrogram-bot.git
cd pyrogram-bot
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Get your credentials

| Credential | Where to get it |
|------------|----------------|
| `API_ID` | [my.telegram.org](https://my.telegram.org) → App configuration |
| `API_HASH` | [my.telegram.org](https://my.telegram.org) → App configuration |
| `BOT_TOKEN` | [@BotFather](https://t.me/BotFather) → `/newbot` |

### 4. Set environment variables

**Linux / macOS:**
```bash
export API_ID=123456
export API_HASH="your_api_hash_here"
export BOT_TOKEN="your_bot_token_here"
```

**Windows (Command Prompt):**
```cmd
set API_ID=123456
set API_HASH=your_api_hash_here
set BOT_TOKEN=your_bot_token_here
```

Or simply replace the placeholder values directly in `pyrogram_bot.py`.

---

## 🚀 Running the Bot

```bash
python pyrogram_bot.py
```

You should see:
```
Bot is running... Press Ctrl+C to stop.
```

---

## 💬 Commands

| Command | Description |
|---------|-------------|
| `/start` | Bot greets and mentions you by name |

---

## 📁 Project Structure

```
pyrogram-bot/
├── pyrogram_bot.py   # Main bot file
├── requirements.txt  # Python dependencies
└── README.md         # This file
```

---

## 📦 Dependencies

| Package | Purpose |
|---------|---------|
| `pyrogram` | Telegram MTProto client framework |
| `tgcrypto` | Fast cryptography (optional but recommended) |

---

## 📝 Notes

- A `my_bot.session` file will be created automatically on first run — this stores your session and should not be shared.
- To stop the bot, press `Ctrl+C` in the terminal.
