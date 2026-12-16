import asyncio
import os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher
from handlers import router

load_dotenv()
token = os.getenv("BOT_TOKEN")
bot = Bot(token)
dp = Dispatcher()

async def amain():
    dp.include_router(router)
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(amain())


