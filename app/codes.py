"""Генерація коротких кодів. Чиста логіка без БД, тому тестується юніт-тестами."""

import secrets

# Без 0/O та 1/l/I, щоб код було легко прочитати
ALPHABET = "23456789abcdefghjkmnpqrstuvwxyzABCDEFGHJKLMNPQRSTUVWXYZ"


def generate_code(length: int = 6) -> str:
    if length < 4:
        raise ValueError("length must be at least 4")
    return "".join(secrets.choice(ALPHABET) for _ in range(length))
