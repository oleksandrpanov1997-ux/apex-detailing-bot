from datetime import UTC, datetime

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from bot.services.db.models import Lead


class LeadRepository:
    def __init__(self, session_factory: async_sessionmaker[AsyncSession]) -> None:
        self._session_factory = session_factory

    async def create(
        self,
        *,
        tg_user_id: int,
        username: str | None,
        car: str,
        service: str,
        datetime_text: str,
        name_contact: str,
    ) -> Lead:
        lead = Lead(
            tg_user_id=tg_user_id,
            username=username,
            car=car,
            service=service,
            datetime_text=datetime_text,
            name_contact=name_contact,
            created_at=datetime.now(UTC),
        )
        async with self._session_factory() as session:
            session.add(lead)
            await session.commit()
            await session.refresh(lead)
            return lead

    async def last(self, limit: int = 10) -> list[Lead]:
        async with self._session_factory() as session:
            result = await session.execute(
                select(Lead).order_by(Lead.id.desc()).limit(limit)
            )
            return list(result.scalars().all())
