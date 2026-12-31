from aiogram import F, Router
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from bot.keyboards.inline import (
    CB_ASK,
    CB_BOOK,
    CB_PRICE,
    booking_cancel_keyboard,
    main_menu_keyboard,
)
from bot.states.booking import BookingStates
from bot.texts import ASK_CAR, ASK_QUESTION_PROMPT, GREETING, PRICE_LIST

router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext) -> None:
    await state.clear()
    await message.answer(GREETING, reply_markup=main_menu_keyboard())


@router.callback_query(F.data == CB_PRICE)
async def show_price(callback: CallbackQuery) -> None:
    await callback.answer()
    if callback.message:
        await callback.message.answer(PRICE_LIST, reply_markup=main_menu_keyboard())


@router.callback_query(F.data == CB_ASK)
async def start_question(callback: CallbackQuery, state: FSMContext) -> None:
    await callback.answer()
    await state.clear()
    await state.update_data(free_dialogue=True)
    if callback.message:
        await callback.message.answer(ASK_QUESTION_PROMPT)


@router.callback_query(F.data == CB_BOOK)
async def start_booking(callback: CallbackQuery, state: FSMContext) -> None:
    await callback.answer()
    await state.clear()
    await state.set_state(BookingStates.car)
    if callback.message:
        await callback.message.answer(ASK_CAR, reply_markup=booking_cancel_keyboard())
