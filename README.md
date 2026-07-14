# Telegram Channel Automation Bot

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://python.org)
[![aiogram](https://img.shields.io/badge/aiogram-3.x-blue.svg)](https://github.com/aiogram/aiogram)
[![Groq](https://img.shields.io/badge/Groq-API-orange.svg)](https://console.groq.com)
[![Gemini](https://img.shields.io/badge/Google_Gemini-API-blue.svg)](https://makersuite.google.com)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

    Automated Telegram channel posting with AI-powered voice transcription, content generation, smart channel selection, and admin approval workflow.

## ✨ Features

| Feature | Description |
|---------|-------------|
| **Voice Transcription** | Whisper-large-v3 (Groq) or Gemini 2.5 Flash |
| **AI Post Generation** | LLaMA-3.3-70B (Groq) or Gemini 2.5 Flash |
| **Smart Channel Selection** | AI matches content to appropriate channel |
| **Approval Workflow** | Inline ✅ Approve / ❌ Reject buttons |
| **Channel Auto-Management** | Add/remove channels when bot joins/leaves |
| **Admin Hierarchy** | Base admins + dynamic admin management |
| **Dual AI Providers** | Groq (primary) + Google Gemini (fallback) |

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- Telegram Bot Token ([@BotFather](https://t.me/BotFather))
- Groq API Key ([console.groq.com](https://console.groq.com))
- Google Gemini API Key ([makersuite.google.com](https://makersuite.google.com))

### 1. Clone & Configure
```bash
git clone https://github.com/abdur/telegram-channel-automation.git
cd telegram-channel-automation

cp .env.example .env
# Edit .env with your credentials
```

### 2. Required Environment Variables
```env
# Bot
BOT_TOKEN=your_telegram_bot_token_here

# AI Providers (at least one required)
GROQ_API_KEY=gsk_your_groq_api_key_here
GEMINI_API_KEY=your_gemini_api_key_here
```

### 3. Run the Bot
**Development (Polling):**
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

**Production (Webhook):**
```bash
# Set webhook URL first
python set_webhook.py

# Run webhook server
python webhook_app.py
```

## 🤖 Bot Commands

### Base Admins Only
| Command | Description |
|---------|-------------|
| `/addadmin <chat_id>` | Promote user to admin |
| `/removeadmin <chat_id>` | Demote admin (base admins only) |

### All Admins
| Command | Description |
|---------|-------------|
| `/start` | Welcome message |
| `/help` | Show available commands |
| **Voice message** | Transcribe → Generate post → Select channel → Preview → Approve |
| **Text message** | Generate post → Select channel → Preview → Approve |

## 🔄 Workflow

```mermaid
graph LR
    A[Admin sends voice/text] --> B[Transcription]
    B --> C[Post Generation]
    C --> D[Channel Selection]
    D --> E[Admin Preview with Buttons]
    E --> F{Approve?}
    F -->|✅ Yes| G[Post to Channel]
    F -->|❌ No| H[Discard Post]
```

1. **Admin** sends voice message or text prompt
2. **AI** transcribes voice (Whisper) and generates formatted post (LLaMA/Gemini)
3. **AI** selects appropriate channel based on content
4. **Bot** sends preview with ✅ Approve / ❌ Reject buttons
5. **Admin** clicks Approve → Post published to channel
6. **Admin** clicks Reject → Post discarded

## 📁 Project Structure

```
channel-automation-bot/
├── main.py                 # Entry point (polling)
├── config.py               # Configuration from .env
├── requirements.txt        # Dependencies
├── channels.json           # Channel storage (auto-managed)
├── admins.json             # Admin storage (auto-managed)
├── storage.py              # In-memory pending posts
├── channels.py             # Channel CRUD operations
├── admins.py               # Admin CRUD operations
├── gemini_client.py        # Groq API client (primary)
├── gemini_client1.py       # Google Gemini API client
├── webhook_app.py          # Flask webhook server
├── set_webhook.py          # Webhook setup script
└── handlers/
    ├── __init__.py
    ├── admin.py            # /addadmin, /removeadmin
    ├── approval.py         # Approve/reject callbacks
    ├── membership.py       # Channel join/leave events
    └── voice.py            # Voice/text processing flow
```

## ⚙️ Configuration

### Base Admins (`config.py`)
```python
ADMIN_ID = {1924975639, 5991134509}  # Cannot be removed via bot
```

### AI Models
| Task | Groq Model | Gemini Model |
|------|------------|--------------|
| Transcription | `whisper-large-v3` | `gemini-2.5-flash` |
| Post Generation | `llama-3.3-70b-versatile` | `gemini-2.5-flash` |
| Channel Selection | `llama-3.3-70b-versatile` | `gemini-2.5-flash` |

## 🐳 Docker Deployment

```dockerfile
# Dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "main.py"]
```

```bash
docker build -t channel-bot .
docker run -d --env-file .env channel-bot
```

## 🔐 Security Notes

- **Never commit `.env`** — Already in `.gitignore`
- Base admins in `config.py` cannot be removed via bot commands
- Only registered admins can interact with the bot
- Voice files deleted after transcription
- Store API keys securely in production (environment variables, secrets manager)

## 🛠 Development

```bash
# Install dev dependencies
pip install -r requirements.txt

# Run with auto-reload (install watchdog)
watchmedo auto-restart --pattern="*.py" -- python main.py
```

## 📝 License

MIT License — see [LICENSE](LICENSE) for details.

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## 📞 Support

- Issues: [GitHub Issues](https://github.com/abdur/telegram-channel-automation/issues)
- Discussions: [GitHub Discussions](https://github.com/abdur/telegram-channel-automation/discussions)

---

**Built with ❤️ using aiogram, Groq AI, Google Gemini, and python-dotenv**