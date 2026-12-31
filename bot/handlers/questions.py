from collections import defaultdict, deque

from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from bot.keyboards.inline import main_menu_keyboard
from bot.services.ai import AIService
from bot.texts import EMPTY_INPUT

router = Router()

_HISTORY: dict[int, deque[dict[str, str]]] = defaultdict(lambda: deque(maxlen=8))


@router.message(F.text)
async def free_text(message: Message, state: FSMContext, ai: AIService) -> None:
    current = await state.get_state()
    if current is not None:
        return

    text = (message.text or "").strip()
    if not text:
        await message.answer(EMPTY_INPUT)
        return
    if text.startswith("/"):
        return

    user_id = message.from_user.id if message.from_user else message.chat.id
    history = list(_HISTORY[user_id])
    answer = await ai.reply(text, history=history)
    _HISTORY[user_id].append({"role": "user", "content": text})
    _HISTORY[user_id].append({"role": "assistant", "content": answer})
    await message.answer(answer, reply_markup=main_menu_keyboard())
