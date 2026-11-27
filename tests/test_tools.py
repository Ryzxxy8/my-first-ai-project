import pytest

from src.tools import calculate


def test_basic_arithmetic() -> None:
    assert calculate("(12 + 8) * 3") == "60"


def test_division() -> None:
    assert calculate("10 / 4") == "2.5"


def test_unary_numbers() -> None:
    assert calculate("-5 + 8") == "3"


def test_rejects_python_code() -> None:
    with pytest.raises(ValueError):
        calculate("__import__('os').system('echo unsafe')")


def test_rejects_large_exponent() -> None:
    with pytest.raises(ValueError):
        calculate("2 ** 100")


def test_rejects_division_by_zero() -> None:
    with pytest.raises(ValueError):
        calculate("1 / 0")
