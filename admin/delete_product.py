from aiogram import Router
from aiogram.types import CallbackQuery
from admin.add_product import products

router = Router()

@router.callback_query(lambda c: c.data.startswith('del_'))
async def delete_product(callback_query: CallbackQuery):
    product_id = int(callback_query.data[4:])
    if product_id in products:
        del products[product_id]
        await callback_query.message.answer(f'Товар ID {product_id} удален')
    else:
        await callback_query.message.answer('Товар не найден')
