from aiogram import Router
from .client_commands import router as client_commands_router
from .client_mebele import router as client_mebele_router  # подключаем хэндлеры с кнопками
from .admin_commands import router as admin_router

router = Router()
router.include_router(client_commands_router)
router.include_router(client_mebele_router)  # важно!
router.include_router(admin_router)
