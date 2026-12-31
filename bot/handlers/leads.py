from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from bot.config import get_settings
from bot.services.db.leads import LeadRepository
from bot.texts import ADMIN_ONLY, LEADS_EMPTY, LEADS_HEADER

router = Router()


def _is_admin_chat(message: Message) -> bool:
    settings = get_settings()
    return bool(settings.admin_chat_id) and message.chat.id == settings.admin_chat_id


@router.message(Command("leads"))
async def cmd_leads(message: Message, leads: LeadRepository) -> None:
    if not _is_admin_chat(message):
        await message.answer(ADMIN_ONLY)
        return

    items = await leads.last(10)
    if not items:
        await message.answer(LEADS_EMPTY)
        return

    lines = [LEADS_HEADER]
    for lead in items:
        username = f"@{lead.username}" if lead.username else "—"
        lines.append(
            f"#{lead.id} | {lead.created_at} | tg:{lead.tg_user_id} | {username}\n"
            f"{lead.car} | {lead.service} | {lead.datetime_text} | {lead.name_contact}"
        )
    await message.answer("\n\n".join(lines))
