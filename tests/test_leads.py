from pathlib import Path

import pytest
from bot.services.db.leads import LeadRepository
from bot.services.db.session import create_engine_and_sessionmaker, init_db


@pytest.fixture
async def repo(tmp_path: Path):
    db_path = tmp_path / "leads.db"
    engine, session_factory = create_engine_and_sessionmaker(
        f"sqlite+aiosqlite:///{db_path}"
    )
    await init_db(engine)
    yield LeadRepository(session_factory)
    await engine.dispose()


async def test_create_and_last_leads(repo: LeadRepository) -> None:
    first = await repo.create(
        tg_user_id=111,
        username="alice",
        car="BMW X5",
        service="Мойка + воск",
        datetime_text="завтра 12:00",
        name_contact="Алиса +49111",
    )
    second = await repo.create(
        tg_user_id=222,
        username=None,
        car="Audi A4",
        service="Нужна консультация",
        datetime_text="пятница вечером",
        name_contact="Боб",
    )

    assert first.id is not None
    assert second.id is not None
    assert first.tg_user_id == 111
    assert first.username == "alice"
    assert first.car == "BMW X5"
    assert first.service == "Мойка + воск"
    assert first.datetime_text == "завтра 12:00"
    assert first.name_contact == "Алиса +49111"
    assert first.created_at is not None

    last = await repo.last(10)
    assert [lead.id for lead in last] == [second.id, first.id]


async def test_last_respects_limit(repo: LeadRepository) -> None:
    for index in range(12):
        await repo.create(
            tg_user_id=index,
            username=None,
            car=f"Car {index}",
            service="Мойка + воск",
            datetime_text="сегодня",
            name_contact=f"User {index}",
        )

    last = await repo.last(10)
    assert len(last) == 10
    assert last[0].car == "Car 11"
    assert last[-1].car == "Car 2"
