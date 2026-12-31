import asyncio
import logging
import sys

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.fsm.storage.memory import MemoryStorage

from bot.config import get_settings
from bot.handlers import setup_routers
from bot.services.ai import AIService
from bot.services.db.leads import LeadRepository
from bot.services.db.session import create_engine_and_sessionmaker, init_db

logger = logging.getLogger(__name__)


async def main() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )
    settings = get_settings()
    if not settings.bot_token.strip():
        logger.error("BOT_TOKEN is empty. Copy .env.example to .env and set BOT_TOKEN.")
        sys.exit(1)

    engine, session_factory = create_engine_and_sessionmaker(settings.database_url)
    await init_db(engine)
    leads = LeadRepository(session_factory)
    ai = AIService(settings)

    bot = Bot(
        token=settings.bot_token,
        default=DefaultBotProperties(parse_mode=None),
    )
    dispatcher = Dispatcher(storage=MemoryStorage())
    dispatcher["leads"] = leads
    dispatcher["ai"] = ai
    dispatcher.include_router(setup_routers())

    logger.info(
        "Starting APEX Detailing bot (AI provider=%s, key_set=%s)",
        settings.ai_provider,
        settings.has_ai_key,
    )
    try:
        await dispatcher.start_polling(bot)
    finally:
        await engine.dispose()
        await bot.session.close()


if __name__ == "__main__":
    asyncio.run(main())
