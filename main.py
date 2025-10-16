import asyncio
import logging
from aiogram import Bot, Dispatcher
from handlers import router
from database.models import create_tables
from config import TOKEN

async def main():
    logging.basicConfig(level=logging.INFO)
    bot = Bot(TOKEN)
    dp = Dispatcher()
    dp.include_router(router)

    create_tables()

    print('бот работает!')
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())
