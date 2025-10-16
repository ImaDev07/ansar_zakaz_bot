from aiogram import Router
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton, InputMediaPhoto
from admin.add_product import products

router = Router()

@router.message(commands=['list_products'])
async def list_products(message: Message):
    if not products:
        await message.answer("Товары отсутствуют")
        return
    for p_id, product in products.items():
        keyboard = InlineKeyboardMarkup(row_width=2)
        keyboard.add(
            InlineKeyboardButton("Редактировать", callback_data=f"edit_{p_id}"),
            InlineKeyboardButton("Удалить", callback_data=f"del_{p_id}")
        )
        media = [InputMediaPhoto(media=photo) for photo in product['photos']]
        await message.answer_media_group(media)
        info = (
            f"ID: {product['id']}\n"
            f"Название: {product['name']}\n"
            f"Категория: {product['category']}\n"
            f"Страна: {product['country']}\n"
            f"Тип: {product['type']}\n"
            f"Цена: {product['price']}\n"
            f"Описание: {product['description']}"
        )
        await message.answer(info, reply_markup=keyboard)
