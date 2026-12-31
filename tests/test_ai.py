import pytest
from bot.config import Settings
from bot.services.ai import AIService
from bot.texts import FALLBACK_BOOKING_HINT


@pytest.mark.asyncio
async def test_empty_api_key_uses_fallback() -> None:
    settings = Settings(
        bot_token="test",
        admin_chat_id=1,
        ai_api_key="",
        database_url="sqlite+aiosqlite:///:memory:",
    )
    service = AIService(settings)
    answer = await service.reply("Сколько стоит полировка?")
    assert "от €350" in answer
    assert FALLBACK_BOOKING_HINT in answer


@pytest.mark.asyncio
async def test_ai_error_uses_fallback(monkeypatch: pytest.MonkeyPatch) -> None:
    settings = Settings(
        bot_token="test",
        admin_chat_id=1,
        ai_api_key="dummy-key",
        database_url="sqlite+aiosqlite:///:memory:",
        ai_provider="openai",
    )
    service = AIService(settings)

    async def boom(*_args, **_kwargs):
        raise RuntimeError("provider down")

    monkeypatch.setattr(service, "_openai", boom)
    answer = await service.reply("керамика")
    assert "от €650" in answer
    assert FALLBACK_BOOKING_HINT in answer
