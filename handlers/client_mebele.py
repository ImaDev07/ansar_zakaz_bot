from aiogram import Router, F
from aiogram.types import CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton, InputMediaPhoto, Message
from aiogram.fsm.context import FSMContext
from states.mebele_bro import BronForm
from database import crud
from config import ID_ADMIN
import re

router = Router()

# Обработка категорий
@router.callback_query(F.data.startswith("cat:"))
async def handle_category(callback: CallbackQuery):
    data = callback.data.split(":")[1]

    if data == "about":
        await callback.message.answer(
            "📞 Контакты:\n"
            "🏢 Компания по продаже мебели\n"
            "📍 Город, ул. Мебельная, 10\n"
            "📱 +7 (999) 123-45-67"
        )
        await callback.answer()
        return

    # Простейшие подкатегории
    subcats = {
        "спальная": ["Российская", "Турецкая", "Кровати"],
        "кухонная": ["Прямая", "Угловая"],
        "мягкая": ["Российская", "Турецкая"],
        "столы": ["Российская", "Турецкая"],
        "тумбы": ["Российская", "Турецкая"],
        "матрасы": ["Российская", "Турецкая"],
        "шкафы": ["Российская", "Турецкая"]
    }

    if data not in subcats:
        await callback.message.answer("❌ Неизвестная категория.")
        await callback.answer()
        return

    buttons = [
        [InlineKeyboardButton(text=sub, callback_data=f"subcat:{data}:{sub.lower()}")]
        for sub in subcats[data]
    ]
    buttons.append([InlineKeyboardButton(text="⬅️ Назад", callback_data="назад")])

    await callback.message.answer(
        f"Категория: {data.capitalize()}\nВыберите подкатегорию:",
        reply_markup=InlineKeyboardMarkup(inline_keyboard=buttons)
    )
    await callback.answer()

# Подкатегория
@router.callback_query(F.data.startswith("subcat:"))
async def handle_subcat(callback: CallbackQuery):
    _, cat_code, subcat_code = callback.data.split(":")
    # Показываем товары
    await show_products(callback, cat_code, subcat_code)

# Назад
@router.callback_query(F.data == "назад")
async def handle_back(callback: CallbackQuery):
    # Просто заново вызываем старт
    from handlers.client_commands import start_cmd
    await start_cmd(callback.message)
    await callback.answer()

# Функция отображения товаров
async def show_products(callback: CallbackQuery, cat_code: str, subcat: str):
    category_map = {
        "мягкая": "🛋 Мягкая мебель",
        "кухонная": "🍳 Кухонная мебель",
        "спальная": "🛏 Спальная мебель",
        "столы": "📚 Столы и стулья",
        "тумбы": "📺 Тумбы и комоды",
        "матрасы": "🛏 Матрасы",
        "шкафы": "🚪 Шкафы"
    }
    category_name = category_map.get(cat_code)
    categories = crud.get_categories()
    category = next((c for c in categories if c["name"] == category_name), None)
    if not category:
        await callback.message.answer("❌ Категория не найдена")
        await callback.answer()
        return

    products = crud.get_products_by_category(category["id"], subcat)
    if not products:
        await callback.message.answer("⚠️ Товары пока не добавлены")
        await callback.answer()
        return

    kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(f"{p['title']} — {p['price']}₽", callback_data=f"prod:{p['id']}")]
            for p in products
        ] + [[InlineKeyboardButton(text="⬅️ Назад", callback_data="назад")]]
    )

    await callback.message.answer("📦 Товары:", reply_markup=kb)
    await callback.answer()
