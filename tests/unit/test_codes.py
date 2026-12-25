import pytest

from app.codes import ALPHABET, generate_code


def test_code_has_requested_length():
    assert len(generate_code(8)) == 8


def test_code_uses_only_allowed_characters():
    assert set(generate_code(200)) <= set(ALPHABET)


def test_codes_are_different():
    assert len({generate_code() for _ in range(100)}) == 100


def test_too_short_code_is_rejected():
    with pytest.raises(ValueError):
        generate_code(3)
