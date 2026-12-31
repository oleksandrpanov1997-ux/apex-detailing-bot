from aiogram import Router

from bot.handlers.booking import router as booking_router
from bot.handlers.leads import router as leads_router
from bot.handlers.questions import router as questions_router
from bot.handlers.start import router as start_router


def setup_routers() -> Router:
    root = Router()
    root.include_router(start_router)
    root.include_router(booking_router)
    root.include_router(leads_router)
    root.include_router(questions_router)
    return root
