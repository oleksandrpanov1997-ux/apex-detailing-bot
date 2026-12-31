# APEX Detailing — Telegram bot (demo)

Демо-бот для квалификации лидов и записи в детейлинг-центр APEX Detailing.

Бот отвечает как ИИ-администратор: цены и сроки только из базы знаний, запись через FSM, лиды сохраняются в SQLite и пересылаются администратору.

## Структура проекта

```
.
├── bot/
│   ├── main.py                 # точка входа
│   ├── config.py               # pydantic-settings
│   ├── texts.py                # все пользовательские тексты
│   ├── knowledge.py            # база знаний и system prompt
│   ├── handlers/
│   │   ├── start.py            # /start и главное меню
│   │   ├── booking.py          # FSM записи
│   │   ├── questions.py        # свободный диалог
│   │   └── leads.py            # /leads для администратора
│   ├── keyboards/
│   │   └── inline.py
│   ├── states/
│   │   └── booking.py
│   └── services/
│       ├── ai.py               # OpenAI / Gemini
│       ├── fallback.py         # ответы по ключевым словам
│       └── db/
│           ├── models.py       # таблица leads
│           ├── session.py
│           └── leads.py        # репозиторий
├── tests/
├── data/                       # локальный SQLite (создаётся при запуске)
├── .env.example
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── requirements-dev.txt
└── pyproject.toml
```

## Переменные окружения

| Переменная | Обязательная | Описание |
|---|---|---|
| `BOT_TOKEN` | да | Токен Telegram-бота от BotFather |
| `ADMIN_CHAT_ID` | да | Chat id администратора: сюда уходит карточка лида, только этот чат может вызвать `/leads` |
| `AI_API_KEY` | да* | Ключ OpenAI или Gemini. Если пусто, бот не падает и отвечает по ключевым словам прайса |
| `DATABASE_URL` | да | Строка SQLAlchemy, например `sqlite+aiosqlite:///./data/leads.db` |
| `AI_PROVIDER` | нет | `openai` (по умолчанию) или `gemini` |
| `AI_MODEL` | нет | Модель. Пустое значение: `gpt-4o-mini` для OpenAI, `gemini-2.0-flash` для Gemini |

\*Переменная должна быть в `.env`, значение может быть пустым.

Секреты в репозиторий не коммитятся. Файл `.env` в `.gitignore`.

## Запуск локально

```bash
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# заполните BOT_TOKEN, ADMIN_CHAT_ID, при необходимости AI_API_KEY
python -m bot.main
```

Для разработки и проверок:

```bash
pip install -r requirements-dev.txt
python -m compileall .
ruff check .
pytest
```

## Запуск через Docker

```bash
cp .env.example .env
# заполните переменные в .env
docker compose up -d --build
```

SQLite-файл хранится в volume `sqlite_data` (`/app/data/leads.db` внутри контейнера).

Остановка:

```bash
docker compose down
```

## Сценарии

1. `/start` — приветствие и кнопки «Прайс и услуги», «Записаться», «Задать вопрос».
2. Запись: марка и модель → услуга → дата/время → имя и контакт. Лид пишется в таблицу `leads`, клиент получает подтверждение, администратор — карточку заявки. Есть отмена.
3. `/leads` — последние 10 заявок, только для `ADMIN_CHAT_ID`.
4. Без `AI_API_KEY` или при ошибке AI API — ответ по ключевым словам прайса и предложение нажать «Записаться».

Тексты, которых нет в ТЗ, собраны в `bot/texts.py` и помечены `[ТРЕБУЕТСЯ ТЕКСТ]`.
