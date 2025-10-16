from aiogram import Router
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton, ContentType
from aiogram.fsm.context import FSMContext
from states.admin_state import Products_State

router = Router()
products = {}
product_counter = 0

@router.message(commands=['add_product'])
async def cmd_add_product(message: Message):
    await message.answer('Введите название товара:')
    await Products_State.name.set()

@router.message(Products_State.name)
async def process_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await message.answer('Введите страну производства:')
    await Products_State.country.set()

@router.message(Products_State.country)
async def process_country(message: Message, state: FSMContext):
    await state.update_data(country=message.text)
    keyboard = InlineKeyboardMarkup(row_width=2)
    keyboard.add(
        InlineKeyboardButton("Кровати", callback_data='cat_кровати'),
        InlineKeyboardButton("Столы", callback_data='cat_столы'),
        InlineKeyboardButton("Шкафы", callback_data='cat_шкафы'),
    )
    await message.answer("Выберите категорию товара:", reply_markup=keyboard)
    await Products_State.category.set()

@router.callback_query(lambda c: c.data.startswith('cat_'), state=Products_State.category)
async def process_category(callback_query: CallbackQuery, state: FSMContext):
    category = callback_query.data[4:]
    await state.update_data(category=category)
    keyboard = InlineKeyboardMarkup(row_width=2)
    keyboard.add(
        InlineKeyboardButton("Прямая", callback_data="type_прямая"),
        InlineKeyboardButton("Угловая", callback_data="type_угловая"),
        InlineKeyboardButton("Другая", callback_data="type_другая"),
    )
    await callback_query.message.edit_text(f"Категория: {category}\nВыберите тип:", reply_markup=keyboard)
    await Products_State.prod_type.set()

@router.callback_query(lambda c: c.data.startswith('type_'), state=Products_State.prod_type)
async def process_type(callback_query: CallbackQuery, state: FSMContext):
    prod_type = callback_query.data[5:]
    await state.update_data(prod_type=prod_type)
    await callback_query.message.edit_text(f"Тип товара: {prod_type}\nВведите цену (цифрой):")
    await Products_State.price.set()

@router.message(Products_State.price)
async def process_price(message: Message, state: FSMContext):
    global product_counter
    if not message.text.isdigit():
        await message.answer("Пожалуйста, введите цену числом.")
        return
    await state.update_data(price=int(message.text))
    await message.answer("Отправьте фото товара (до 5 шт.), или /done для завершения.")
    await state.update_data(photos=[])
    await Products_State.photos.set()

@router.message(Products_State.photos, content_types=ContentType.PHOTO)
async def process_photos(message: Message, state: FSMContext):
    data = await state.get_data()
    photos = data.get('photos', [])
    if len(photos) >= 5:
        await message.answer("Максимум 5 фотографий")
        return
    photos.append(message.photo[-1].file_id)
    await state.update_data(photos=photos)
    await message.answer(f"Фото добавлено ({len(photos)}/5). Следующее фото или /done.")

@router.message(Products_State.photos, commands=['done'])
async def finish_photos(message: Message, state: FSMContext):
    data = await state.get_data()
    photos = data.get('photos', [])
    if not photos:
        await message.answer("Нужно хотя бы одно фото.")
        return
    await message.answer("Введите описание товара:")
    await Products_State.description.set()

@router.message(Products_State.description)
async def process_description(message: Message, state: FSMContext):
    global product_counter
    product_counter += 1
    data = await state.get_data()
    product_id = product_counter
    product = {
        'id': product_id,
        'name': data['name'],
        'country': data['country'],
        'category': data['category'],
        'type': data['prod_type'],
        'price': data['price'],
        'photos': data['photos'],
        'description': message.text,
    }
    products[product_id] = product
    await message.answer(f"Товар добавлен с ID {product_id}.")
    await state.clear()
