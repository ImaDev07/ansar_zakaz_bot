from aiogram import Router
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery
from states.admin_state import Products_State
from admin.add_product import products

router = Router()

@router.callback_query(lambda c: c.data.startswith('edit_'))
async def edit_product_menu(callback_query: CallbackQuery):
    product_id = int(callback_query.data[5:])
    if product_id not in products:
        await callback_query.message.answer('Товар не найден')
        return
    keyboard = InlineKeyboardMarkup(row_width=1)
    keyboard.add(
        InlineKeyboardButton("Изменить цену", callback_data="edit_price"),
        InlineKeyboardButton("Отмена", callback_data="cancel_edit")
    )
    await callback_query.message.answer(f"Редактирование товара ID {product_id}", reply_markup=keyboard)

@router.callback_query(lambda c: c.data == "edit_price")
async def edit_price_query(callback_query: CallbackQuery):
    await Products_State.price.set()
    await callback_query.message.answer("Введите новую цену:")

@router.message(Products_State.price)
async def save_new_price(message: Message):
    # Ищем последний product
    if not message.text.isdigit():
        await message.answer("Введите цену числом.")
        return
    last_id = max(products.keys())
    products[last_id]['price'] = int(message.text)
    await message.answer(f"Цена товара ID {last_id} обновлена на {message.text} ₽")
