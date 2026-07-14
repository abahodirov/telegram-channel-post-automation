import asyncio
import logging
from aiogram import Bot, Dispatcher
from config import TOKEN
from handlers import voice, approval, membership, admin

logging.basicConfig(level=logging.INFO)

async def main():
    bot = Bot(token=TOKEN)
    dp = Dispatcher()

    dp.include_router(admin.router)
    dp.include_router(membership.router)
    dp.include_router(voice.router)
    dp.include_router(approval.router)

    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())