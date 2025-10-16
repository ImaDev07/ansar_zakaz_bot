from aiogram.state import State, StatesGroup

class Products_State(StatesGroup):
    name = State()
    country = State()
    category = State()
    prod_type = State()
    price = State()
    photos = State()
    description = State()

class RequestState(StatesGroup):
    status = State()
