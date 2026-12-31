from aiogram.fsm.state import State, StatesGroup


class BookingStates(StatesGroup):
    car = State()
    service = State()
    datetime = State()
    contact = State()
