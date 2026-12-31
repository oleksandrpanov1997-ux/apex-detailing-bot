from bot.services.fallback import match_fallback
from bot.texts import FALLBACK_BOOKING_HINT, PRICE_LIST


def test_dry_cleaning_keyword() -> None:
    answer = match_fallback("Сколько стоит химчистка салона?")
    assert "от €190" in answer
    assert FALLBACK_BOOKING_HINT in answer


def test_polish_keyword() -> None:
    answer = match_fallback("Нужна полировка")
    assert "от €350" in answer


def test_ceramic_keyword() -> None:
    answer = match_fallback("керамика на кузов")
    assert "от €650" in answer


def test_ppf_keywords() -> None:
    for text in ("плёнка", "пленка", "PPF", "оклейка"):
        answer = match_fallback(text)
        assert "от €1 200" in answer


def test_wash_wax_keywords() -> None:
    answer = match_fallback("мойка и воск")
    assert "€75" in answer


def test_address_and_hours() -> None:
    address = match_fallback("какой у вас адрес?")
    hours = match_fallback("какой график работы?")
    assert "Берлин" in address
    assert "Лейпциг" in address
    assert "09:00–20:00" in hours


def test_price_list_keyword() -> None:
    answer = match_fallback("пришлите прайс")
    assert PRICE_LIST in answer


def test_unknown_question_suggests_booking() -> None:
    answer = match_fallback("делаете ли вы тонировку стекол?")
    assert "📅 Записаться" in answer
    assert "тониров" not in answer.casefold()
