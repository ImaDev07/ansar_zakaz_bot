from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command  # Aiogram 3.x

router = Router()

@router.message(Command("start"))
async def cmd_start(message: Message):
    await message.answer(
        "Добро пожаловать в административную панель.\n"
        "Доступные команды:\n"
        "/add_product - Добавить товар\n"
        "/list_products - Список товаров\n"
        "/list_requests - Список заявок"
    )
