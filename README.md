# Telegram Channel Automation Bot

A Telegram bot that automates channel posting using AI (Groq Whisper + LLaMA, Google Gemini) for voice transcription, content generation, and channel selection with admin approval workflow.

## Features

- **Voice Transcription**: Transcribes voice messages using Groq Whisper (or Gemini)
- **Content Generation**: Generates formatted Telegram channel posts using LLaMA 3.3 70B (or Gemini)
- **Smart Channel Selection**: AI-powered channel selection based on voice/text content
- **Admin Approval Workflow**: Admin approval/rejection via inline buttons before posting
- **Channel Management**: Auto-add/remove channels when bot is added/removed as admin
- **Admin Management**: Add/remove admins via commands
- **Dual AI Support**: Supports both Groq and Google Gemini APIs

## Architecture

```
Voice/Text Input → Transcription → Post Generation → Channel Selection → Admin Preview → Approval → Channel Post
```

## Tech Stack

- **Framework**: aiogram 3.x (async Telegram Bot API)
- **AI Services**: 
  - Groq (Whisper-large-v3 for transcription, LLaMA-3.3-70B for generation)
  - Google Gemini (Gemini 2.5 Flash for transcription/generation)
- **Storage**: JSON files (channels.json, admins.json)
- **Deployment**: Polling (dev) or Webhook (production)

## Quick Start

### Prerequisites

- Python 3.10+
- Telegram Bot Token (from [@BotFather](https://t.me/BotFather))
- Groq API Key (from [console.groq.com](https://console.groq.com))
- Google Gemini API Key (from [makersuite.google.com](https://makersuite.google.com))

### Installation

```bash
# 1. Clone the repository
git clone <your-repo-url>
cd <repo-name>

# 2. Create virtual environment
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment variables
cp .env.example .env
# Edit .env with your API keys
```

### Environment Variables

Create `.env` file:

```env
BOT_TOKEN=your_telegram_bot_token_here
GEMINI_API_KEY=your_gemini_api_key_here
GROQ_API_KEY=your_groq_api_key_here
```

### Running the Bot

**Development (Polling):**
```bash
python main.py
```

**Production (Webhook):**
```bash
# 1. Set webhook URL (replace with your domain)
python set_webhook.py

# 2. Run webhook server
python webhook_app.py
```

## Usage

### Admin Commands

| Command | Description | Access |
|---------|-------------|--------|
| `/start` | Welcome message | Admins |
| `/help` | Show commands | Admins |
| `/addadmin <chat_id>` | Add admin | Base admins only |
| `/removeadmin <chat_id>` | Remove admin | Base admins only |

### Workflow

1. **Admin sends voice/text** → Bot transcribes & generates post
2. **Bot selects channel** → AI picks appropriate channel
3. **Admin preview** → Post preview sent with ✅ Approve / ❌ Reject buttons
4. **Admin approves** → Post published to channel
5. **Admin rejects** → Post discarded

### Channel Management

- Bot auto-adds channel when added as admin
- Bot auto-removes channel when removed as admin
- Channels stored in `channels.json` (key = lowercase title)

## Configuration

### Base Admins (config.py)
```python
ADMIN_ID = {1924975639, 5991134509}  # Cannot be removed via bot
```

### AI Models (gemini_client.py / gemini_client1.py)
- **Transcription**: `whisper-large-v3` (Groq) or `gemini-2.5-flash` (Gemini)
- **Post Generation**: `llama-3.3-70b-versatile` (Groq) or `gemini-2.5-flash` (Gemini)
- **Channel Selection**: Same as generation model

## Project Structure

```
bot/
├── main.py                 # Entry point, bot initialization
├── config.py               # Configuration from environment
├── requirements.txt        # Python dependencies
├── channels.json           # Channel storage (auto-managed)
├── admins.json             # Admin storage (auto-managed)
├── storage.py              # In-memory pending posts storage
├── channels.py             # Channel management (JSON)
├── admins.py               # Admin management (JSON)
├── gemini_client.py        # Groq API client (primary)
├── gemini_client1.py       # Google Gemini API client (alt)
├── webhook_app.py          # Flask webhook server
├── set_webhook.py          # Webhook setup script
└── handlers/
    ├── __init__.py
    ├── admin.py            # /addadmin, /removeadmin commands
    ├── approval.py         # Approve/reject callbacks
    ├── membership.py       # Channel join/leave handling
    └── voice.py            # Voice/text handling & approval flow
```

## Deployment

### Docker
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "main.py"]
```

### Systemd Service (Linux)
```ini
[Unit]
Description=Telegram Channel Bot
After=network.target

[Service]
Type=simple
User=botuser
WorkingDirectory=/opt/channel-bot
Environment=PATH=/opt/channel-bot/.venv/bin
ExecStart=/opt/channel-bot/.venv/bin/python main.py
Restart=on-failure

[Install]
WantedBy=multi-user.target
```

### Environment Variables for Production
```env
BOT_TOKEN=your_token
GEMINI_API_KEY=your_key
GROQ_API_KEY=your_key
WEBHOOK_URL=https://yourdomain.com/webhook  # For webhook mode
PORT=8080  # For webhook server
```

## Security Notes

- **Never commit `.env`** - It's in `.gitignore`
- Store API keys securely in production (env vars, secrets manager)
- Base admins in `config.py` cannot be removed via bot commands
- Only admins can use the bot

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Bot doesn't respond | Check `BOT_TOKEN` is correct, bot is running |
| Transcription fails | Verify `GROQ_API_KEY` or `GEMINI_API_KEY` |
| Post generation fails | Check AI API quotas/limits |
| Channel not found | Add bot as admin to channel first |
| Webhook not working | Verify `WEBHOOK_URL` is accessible, SSL valid |

## License

MIT License