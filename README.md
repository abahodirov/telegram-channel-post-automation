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
- **Deployment**: Webhook or polling mode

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
├── gemini_client.py        # Google Gemini API client
├── gemini_client1.py       # Alternative Gemini client
├── handlers/
│   ├── __init__.py
│   ├── admin.py            # Admin commands (/addadmin, /removeadmin)
│   ├── approval.py         # Approve/reject callbacks
│   ├── membership.py       # Channel join/leave handling
│   └── voice.py            # Voice/text handling & approval flow
└── webhook_app.py          # Flask webhook server (optional)
```

## Setup

### Prerequisites

- Python 3.10+
- Telegram Bot Token (from @BotFather)
- Groq API Key (from console.groq.com)
- Google Gemini API Key (from makersuite.google.com)

### Installation

```bash
# Clone repository
git clone <your-repo-url>
cd bot

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # or .venv\Scripts\activate on Windows

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your API keys
```

### Environment Variables

Create `.env` file:

```env
BOT_TOKEN=your_telegram_bot_token
GEMINI_API_KEY=your_gemini_api_key
GROQ_API_KEY=your_groq_api_key
```

### Running

**Polling Mode (Development):**
```bash
python main.py
```

**Webhook Mode (Production):**
```bash
# Set webhook
python set_webhook.py

# Run webhook server
python webhook_app.py
```

## Usage

### Admin Commands

| Command | Description |
|---------|-------------|
| `/start` | Welcome message |
| `/help` | Show commands |
| `/addadmin <chat_id>` | Add admin (base admins only) |
| `/removeadmin <chat_id>` | Remove admin (base admins only) |

### Workflow

1. **Admin sends voice/text** → Bot transcribes & generates post
2. **Bot selects channel** → AI picks appropriate channel
3. **Admin preview** → Post preview sent with Approve/Reject buttons
4. **Admin approves** → Post published to channel
5. **Admin rejects** → Post discarded

### Channel Management

- Bot auto-adds channel when added as admin
- Bot auto-removes channel when removed as admin
- Channels stored in `channels.json` with key = lowercase title

## Configuration

### Base Admins (config.py)
```python
ADMIN_ID = {1924975639, 5991134509}  # Cannot be removed via commands
```

### AI Models (gemini_client.py)
- Transcription: `whisper-large-v3` (Groq) or `gemini-2.5-flash` (Gemini)
- Post Generation: `llama-3.3-70b-versatile` (Groq) or `gemini-2.5-flash` (Gemini)
- Channel Selection: Same as generation model

## Deployment

### Docker (Optional)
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

## File Storage

- `channels.json` - Channel mappings (key → {id, title})
- `admins.json` - Additional admin IDs (base admins in config.py)
- `pending` (memory) - Pending posts awaiting approval

## Security Notes

- Never commit `.env` file
- Store API keys securely
- Base admins in config.py cannot be removed via bot commands
- Only admins can use the bot

## License

MIT License