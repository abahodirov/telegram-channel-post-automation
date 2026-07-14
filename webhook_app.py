import asyncio
from flask import Flask, request, abort
from aiogram import Bot, Dispatcher
from aiogram.types import Update

from config import TOKEN

from handlers import voice, approval, membership, admin

app = Flask(__name__)

bot = Bot(token=TOKEN)
dp = Dispatcher()

dp.include_router(admin.router)
dp.include_router(voice.router)
dp.include_router(approval.router)
dp.include_router(membership.router)


WEBHOOK_PATH = f'/webhook/{TOKEN}'


@app.route(WEBHOOK_PATH, methods=['POST'])
def telegram_webhook():
    data = request.get_json(force=True)
    update = Update.model_validate(data)

    asyncio.run(dp.feed_update(bot, update))

    return "OK"

@app.route('/')
def check():
    return "Bot is running."

