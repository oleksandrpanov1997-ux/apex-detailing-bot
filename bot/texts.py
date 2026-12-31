"""All user-facing strings.

Lines marked with [ТРЕБУЕТСЯ ТЕКСТ] are placeholders for the owner to replace.
Do not add marketing copy, offers, or prices that are not in the knowledge base.
"""

PLACEHOLDER = "[ТРЕБУЕТСЯ ТЕКСТ]"

# Spec-provided greeting and buttons — use exactly as given.
GREETING = (
    "Привет! Я ИИ-администратор APEX Detailing. "
    "Подскажу по ценам, срокам и помогу записать авто на удобное время."
)

BTN_PRICE = "💰 Прайс и услуги"
BTN_BOOK = "📅 Записаться"
BTN_ASK = "❓ Задать вопрос"
BTN_CONSULTATION = "Нужна консультация"
BTN_CANCEL = "Отмена"

# Knowledge-base price list (factual, from the brief).
PRICE_LIST = (
    "Адрес и график: г. Берлин / Лейпциг, ежедневно 09:00–20:00.\n"
    "\n"
    "Прайс:\n"
    "• Комплексная химчистка салона — от €190 (1 день)\n"
    "• Полировка кузова (1 этап) — от €350 (1–2 дня)\n"
    "• Керамическое покрытие кузова (2 слоя) — от €650 (2 дня)\n"
    "• Оклейка защитной плёнкой PPF (передняя часть) — от €1 200 (2–3 дня)\n"
    "• Мойка + воск — €75 (2 часа)"
)

SERVICE_DRY_CLEANING = "Комплексная химчистка салона"
SERVICE_POLISH = "Полировка кузова (1 этап)"
SERVICE_CERAMIC = "Керамическое покрытие кузова (2 слоя)"
SERVICE_PPF = "Оклейка защитной плёнкой PPF (передняя часть)"
SERVICE_WASH = "Мойка + воск"
SERVICE_CONSULTATION = "Нужна консультация"

SERVICES = (
    SERVICE_DRY_CLEANING,
    SERVICE_POLISH,
    SERVICE_CERAMIC,
    SERVICE_PPF,
    SERVICE_WASH,
)

# FSM prompts: short literal questions derived from the step names.
ASK_CAR = "Укажите марку и модель автомобиля."
ASK_SERVICE = "Выберите услугу."
ASK_DATETIME = "Укажите предпочтительные дату и время."
ASK_CONTACT = "Укажите имя и телефон или @username."
ASK_CONTACT_WITH_USERNAME = "Укажите имя и телефон или @username. Можно отправить @{username}."

# Spec-unspecified user-facing copy — keep the placeholder marker.
BOOKING_CONFIRMATION = f"{PLACEHOLDER} Заявка сохранена."
BOOKING_CANCELLED = f"{PLACEHOLDER} Запись отменена."
ASK_QUESTION_PROMPT = f"{PLACEHOLDER} Напишите ваш вопрос."
EMPTY_INPUT = f"{PLACEHOLDER} Сообщение пустое. Повторите ввод."
ADMIN_LEAD_HEADER = f"{PLACEHOLDER} Новая заявка"
LEADS_HEADER = f"{PLACEHOLDER} Последние заявки"
LEADS_EMPTY = f"{PLACEHOLDER} Заявок пока нет."
ADMIN_ONLY = f"{PLACEHOLDER} Команда доступна только администратору."
FALLBACK_BOOKING_HINT = f"{PLACEHOLDER} Для записи нажмите «📅 Записаться»."
FALLBACK_UNKNOWN = (
    f"{PLACEHOLDER} По этому вопросу лучше записаться на консультацию. "
    "Нажмите «📅 Записаться»."
)
