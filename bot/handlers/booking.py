import logging

from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from bot.config import get_settings
from bot.keyboards.inline import (
    CB_CANCEL,
    CB_CONSULTATION,
    CB_SERVICE_PREFIX,
    booking_cancel_keyboard,
    main_menu_keyboard,
    services_keyboard,
)
from bot.services.db.leads import LeadRepository
from bot.states.booking import BookingStates
from bot.texts import (
    ADMIN_LEAD_HEADER,
    ASK_CONTACT,
    ASK_CONTACT_WITH_USERNAME,
    ASK_DATETIME,
    ASK_SERVICE,
    BOOKING_CANCELLED,
    BOOKING_CONFIRMATION,
    EMPTY_INPUT,
    SERVICE_CONSULTATION,
    SERVICES,
)

logger = logging.getLogger(__name__)

router = Router()


def _clean_text(message: Message) -> str:
    return (message.text or "").strip()


@router.callback_query(F.data == CB_CANCEL)
async def cancel_booking(callback: CallbackQuery, state: FSMContext) -> None:
    await callback.answer()
    await state.clear()
    if callback.message:
        await callback.message.answer(BOOKING_CANCELLED, reply_markup=main_menu_keyboard())


@router.message(BookingStates.car, F.text)
async def booking_car(message: Message, state: FSMContext) -> None:
    car = _clean_text(message)
    if not car:
        await message.answer(EMPTY_INPUT, reply_markup=booking_cancel_keyboard())
        return
    await state.update_data(car=car)
    await state.set_state(BookingStates.service)
    await message.answer(ASK_SERVICE, reply_markup=services_keyboard())


@router.callback_query(BookingStates.service, F.data.startswith(CB_SERVICE_PREFIX))
async def booking_service(callback: CallbackQuery, state: FSMContext) -> None:
    await callback.answer()
    data = callback.data or ""
    if data == CB_CONSULTATION:
        service = SERVICE_CONSULTATION
    else:
        try:
            index = int(data.removeprefix(CB_SERVICE_PREFIX))
            service = SERVICES[index]
        except (ValueError, IndexError):
            if callback.message:
                await callback.message.answer(ASK_SERVICE, reply_markup=services_keyboard())
            return
    await state.update_data(service=service)
    await state.set_state(BookingStates.datetime)
    if callback.message:
        await callback.message.answer(ASK_DATETIME, reply_markup=booking_cancel_keyboard())


@router.message(BookingStates.service, F.text)
async def booking_service_text(message: Message) -> None:
    await message.answer(ASK_SERVICE, reply_markup=services_keyboard())


@router.message(BookingStates.datetime, F.text)
async def booking_datetime(message: Message, state: FSMContext) -> None:
    datetime_text = _clean_text(message)
    if not datetime_text:
        await message.answer(EMPTY_INPUT, reply_markup=booking_cancel_keyboard())
        return
    await state.update_data(datetime_text=datetime_text)
    await state.set_state(BookingStates.contact)
    username = message.from_user.username if message.from_user else None
    prompt = (
        ASK_CONTACT_WITH_USERNAME.format(username=username) if username else ASK_CONTACT
    )
    await message.answer(prompt, reply_markup=booking_cancel_keyboard())


@router.message(BookingStates.contact, F.text)
async def booking_contact(
    message: Message,
    state: FSMContext,
    leads: LeadRepository,
) -> None:
    name_contact = _clean_text(message)
    if not name_contact:
        await message.answer(EMPTY_INPUT, reply_markup=booking_cancel_keyboard())
        return

    user = message.from_user
    username = user.username if user else None
    if username and f"@{username}" not in name_contact and username not in name_contact:
        name_contact = f"{name_contact} (@{username})"

    data = await state.get_data()
    lead = await leads.create(
        tg_user_id=user.id if user else 0,
        username=username,
        car=str(data.get("car", "")),
        service=str(data.get("service", "")),
        datetime_text=str(data.get("datetime_text", "")),
        name_contact=name_contact,
    )
    await state.clear()
    await message.answer(BOOKING_CONFIRMATION, reply_markup=main_menu_keyboard())
    await _notify_admin(message, lead)


async def _notify_admin(message: Message, lead) -> None:
    settings = get_settings()
    if not settings.admin_chat_id:
        return
    username = f"@{lead.username}" if lead.username else "—"
    card = (
        f"{ADMIN_LEAD_HEADER}\n"
        f"id: {lead.id}\n"
        f"tg user id: {lead.tg_user_id}\n"
        f"username: {username}\n"
        f"авто: {lead.car}\n"
        f"услуга: {lead.service}\n"
        f"дата/время: {lead.datetime_text}\n"
        f"контакт: {lead.name_contact}\n"
        f"создано: {lead.created_at}"
    )
    try:
        await message.bot.send_message(settings.admin_chat_id, card)
    except Exception:
        logger.exception("Failed to forward lead card to admin chat")
