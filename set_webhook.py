import asyncio
from aiogram import Bot
from config import TOKEN

PA = "abahadirov"

WEBURL = f'https://{PA}.pythonanywhere.com/webhook/{TOKEN}'


async def main():
    bot = Bot(token=TOKEN)
    await bot.set_webhook(WEBURL)
    info = await bot.get_webhook_info()
    print('Webhook set to:', info.url)


if __name__ == "__main__":
    asyncio.run(main())
    