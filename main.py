import asyncio
from aiogram import Bot, Dispatcher
from config import BOT_TOKEN
from handlers import registration

async def main():
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    
    dp.include_router(registration.router)

    print("Bot ishga tushdi...")
    await dp.start_polling(bot)

asyncio.run(main())