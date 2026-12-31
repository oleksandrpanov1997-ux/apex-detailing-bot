from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder

from bot.texts import (
    BTN_ASK,
    BTN_BOOK,
    BTN_CANCEL,
    BTN_CONSULTATION,
    BTN_PRICE,
    SERVICES,
)

CB_PRICE = "menu:price"
CB_BOOK = "menu:book"
CB_ASK = "menu:ask"
CB_CANCEL = "book:cancel"
CB_SERVICE_PREFIX = "book:service:"
CB_CONSULTATION = "book:service:consultation"


def main_menu_keyboard() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.row(InlineKeyboardButton(text=BTN_PRICE, callback_data=CB_PRICE))
    builder.row(InlineKeyboardButton(text=BTN_BOOK, callback_data=CB_BOOK))
    builder.row(InlineKeyboardButton(text=BTN_ASK, callback_data=CB_ASK))
    return builder.as_markup()


def services_keyboard() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for index, name in enumerate(SERVICES):
        builder.row(
            InlineKeyboardButton(
                text=name,
                callback_data=f"{CB_SERVICE_PREFIX}{index}",
            )
        )
    builder.row(
        InlineKeyboardButton(text=BTN_CONSULTATION, callback_data=CB_CONSULTATION)
    )
    builder.row(InlineKeyboardButton(text=BTN_CANCEL, callback_data=CB_CANCEL))
    return builder.as_markup()


def booking_cancel_keyboard() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.row(InlineKeyboardButton(text=BTN_CANCEL, callback_data=CB_CANCEL))
    return builder.as_markup()
