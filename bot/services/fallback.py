"""Keyword fallback when the AI API key is missing or the AI call fails."""

from __future__ import annotations

import re

from bot.knowledge import ADDRESS_AND_HOURS, SERVICE_FACTS
from bot.texts import (
    FALLBACK_BOOKING_HINT,
    FALLBACK_UNKNOWN,
    PRICE_LIST,
    SERVICE_CERAMIC,
    SERVICE_DRY_CLEANING,
    SERVICE_POLISH,
    SERVICE_PPF,
    SERVICE_WASH,
)

_YO_RE = re.compile(r"ё")


def _normalize(text: str) -> str:
    return _YO_RE.sub("е", text.casefold())


# Longer / more specific phrases first so "химчистка" wins over generic "мойка".
_KEYWORD_GROUPS: tuple[tuple[tuple[str, ...], str], ...] = (
    (("химчистк", "химчист"), SERVICE_FACTS[SERVICE_DRY_CLEANING]),
    (("полировк", "полирол"), SERVICE_FACTS[SERVICE_POLISH]),
    (("керамик", "керамическ"), SERVICE_FACTS[SERVICE_CERAMIC]),
    (("пленк", "ppf", "оклейк", "защитн"), SERVICE_FACTS[SERVICE_PPF]),
    (("мойк", "воск"), SERVICE_FACTS[SERVICE_WASH]),
    (("адрес", "берлин", "лейпциг", "где вы", "локац"), ADDRESS_AND_HOURS),
    (
        ("график", "время работы", "часы работы", "когда работа", "режим работы"),
        ADDRESS_AND_HOURS,
    ),
    (("прайс", "цены", "цена", "стоимост", "услуг"), PRICE_LIST),
)


def match_fallback(user_text: str) -> str:
    """Return a KB-based answer for known keywords, otherwise a consultation hint."""
    normalized = _normalize(user_text or "")
    matched: list[str] = []
    seen: set[str] = set()

    for keywords, answer in _KEYWORD_GROUPS:
        if any(keyword in normalized for keyword in keywords):
            if answer not in seen:
                matched.append(answer)
                seen.add(answer)

    if not matched:
        return f"{FALLBACK_UNKNOWN}\n\n{FALLBACK_BOOKING_HINT}"

    body = "\n".join(matched)
    return f"{body}\n\n{FALLBACK_BOOKING_HINT}"
