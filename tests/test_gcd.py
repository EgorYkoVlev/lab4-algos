import pytest

from algorithms.errors import InvalidArgumentTypeError
from algorithms.gcd import gcd_iterative, gcd_recursive


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (48, 18, 6),
        (12, 8, 4),
        (17, 13, 1),
        (25, 25, 25),
        (100, 75, 25),
        (18, 48, 6),
        (5, 0, 5),
        (0, 5, 5),
        (0, 0, 0),
        (-48, 18, 6),
        (48, -18, 6),
        (-48, -18, 6),
    ],
)
def test_gcd(a, b, expected):
    """Позитивные проверки функций нахождения НОД двух чисел."""
    assert gcd_iterative(a, b) == expected
    assert gcd_recursive(a, b) == expected


@pytest.mark.parametrize(
    "a, b",
    [
        ("48", 18),
        (48, "18"),
        (4.5, 2),
        (2, 4.5),
        (None, 5),
        (5, None),
        (True, 5),
        (5, False),
    ],
)
def test_gcd_invalid_input(a, b):
    """Негативные проверки функций нахождения НОД двух чисел при невалидных аргументах."""
    with pytest.raises(InvalidArgumentTypeError):
        gcd_iterative(a, b)

    with pytest.raises(InvalidArgumentTypeError):
        gcd_recursive(a, b)
