"""Async AI wrapper. Provider is chosen by config (openai or gemini)."""

from __future__ import annotations

import logging
from typing import Any

import httpx

from bot.config import Settings
from bot.knowledge import SYSTEM_PROMPT
from bot.services.fallback import match_fallback

logger = logging.getLogger(__name__)

OPENAI_URL = "https://api.openai.com/v1/chat/completions"
GEMINI_URL = (
    "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
)


class AIService:
    def __init__(self, settings: Settings, timeout: float = 30.0) -> None:
        self._settings = settings
        self._timeout = timeout

    async def reply(self, user_text: str, history: list[dict[str, str]] | None = None) -> str:
        if not self._settings.has_ai_key:
            return match_fallback(user_text)

        try:
            provider = self._settings.ai_provider
            if provider == "gemini":
                answer = await self._gemini(user_text, history or [])
            else:
                answer = await self._openai(user_text, history or [])
            cleaned = (answer or "").strip()
            if not cleaned:
                return match_fallback(user_text)
            return cleaned
        except Exception:
            logger.exception("AI request failed; using keyword fallback")
            return match_fallback(user_text)

    async def _openai(self, user_text: str, history: list[dict[str, str]]) -> str:
        messages: list[dict[str, str]] = [{"role": "system", "content": SYSTEM_PROMPT}]
        messages.extend(history)
        messages.append({"role": "user", "content": user_text})
        payload = {
            "model": self._settings.resolved_ai_model,
            "messages": messages,
            "temperature": 0.2,
        }
        headers = {
            "Authorization": f"Bearer {self._settings.ai_api_key}",
            "Content-Type": "application/json",
        }
        async with httpx.AsyncClient(timeout=self._timeout) as client:
            response = await client.post(OPENAI_URL, json=payload, headers=headers)
            response.raise_for_status()
            data = response.json()
        return _extract_openai_text(data)

    async def _gemini(self, user_text: str, history: list[dict[str, str]]) -> str:
        contents: list[dict[str, Any]] = []
        for item in history:
            role = "user" if item.get("role") == "user" else "model"
            contents.append({"role": role, "parts": [{"text": item.get("content", "")}]})
        contents.append({"role": "user", "parts": [{"text": user_text}]})
        payload = {
            "systemInstruction": {"parts": [{"text": SYSTEM_PROMPT}]},
            "contents": contents,
            "generationConfig": {"temperature": 0.2},
        }
        url = GEMINI_URL.format(model=self._settings.resolved_ai_model)
        params = {"key": self._settings.ai_api_key}
        async with httpx.AsyncClient(timeout=self._timeout) as client:
            response = await client.post(url, params=params, json=payload)
            response.raise_for_status()
            data = response.json()
        return _extract_gemini_text(data)


def _extract_openai_text(data: dict[str, Any]) -> str:
    choices = data.get("choices") or []
    if not choices:
        return ""
    message = choices[0].get("message") or {}
    content = message.get("content") or ""
    return str(content)


def _extract_gemini_text(data: dict[str, Any]) -> str:
    candidates = data.get("candidates") or []
    if not candidates:
        return ""
    content = candidates[0].get("content") or {}
    parts = content.get("parts") or []
    texts = [str(part.get("text", "")) for part in parts if part.get("text")]
    return "".join(texts)
