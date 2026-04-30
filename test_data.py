"""Тестовые данные для автотестов"""

from datetime import datetime, timedelta


class TestData:
    """Базовые тестовые данные"""

    BASE_URL = "http://localhost:8080"

    # Данные карт
    APPROVED_CARD = "4444 4444 4444 4441"
    DECLINED_CARD = "4444 4444 4444 4442"
    INVALID_CARD = "5555 5555 5555 5555"
    EMPTY_CARD = ""
    SHORT_CARD = "4444 4444 4444 444"
    ZERO_CARD = "0000 0000 0000 0000"

    # Данные для валидных форм
    VALID_MONTH = f"{datetime.now().month:02d}"
    VALID_YEAR = f"{(datetime.now() + timedelta(days=365)).year % 100:02d}"
    VALID_OWNER = "Ivan Petrov"
    VALID_CVC = "123"

    # Негативные данные для месяцев
    EMPTY_MONTH = ""
    INVALID_MONTH_00 = "00"
    INVALID_MONTH_13 = "13"
    INVALID_MONTH_SINGLE = "5"

    # Негативные данные для годов
    EMPTY_YEAR = ""
    PAST_YEAR = f"{(datetime.now() - timedelta(days=366)).year % 100:02d}"
    FAR_FUTURE_YEAR = f"{(datetime.now() + timedelta(days=365 * 6)).year % 100:02d}"

    # Негативные данные для владельца
    EMPTY_OWNER = ""
    CYRILLIC_OWNER = "Иван Петров"
    NUMERIC_OWNER = "Ivan123 Petrov"
    SPECIAL_CHAR_OWNER = "Ivan@ Petrov#"
    SINGLE_WORD_OWNER = "Ivan"
    LONG_OWNER = "A" * 255

    # Негативные данные для CVC
    EMPTY_CVC = ""
    TWO_DIGIT_CVC = "12"
    SINGLE_DIGIT_CVC = "1"
    ZERO_CVC = "000"


def generate_valid_data():
    """Генерация валидных данных для формы"""
    return {
        "number": TestData.APPROVED_CARD,
        "month": TestData.VALID_MONTH,
        "year": TestData.VALID_YEAR,
        "holder": TestData.VALID_OWNER,
        "cvc": TestData.VALID_CVC,
    }