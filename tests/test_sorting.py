import random

import pytest

from algorithms.errors import InvalidArgumentTypeError
from algorithms.sorting import bubble_sort


@pytest.mark.parametrize(
    "data, expected",
    [
        ([], []),
        ([5], [5]),
        ([3, 1, 4, 2], [1, 2, 3, 4]),
        ([1, 2, 3, 4], [1, 2, 3, 4]),
        ([4, 3, 2, 1], [1, 2, 3, 4]),
        ([3, 1, 3, 1], [1, 1, 3, 3]),
        ([-3, 2, -1, 0], [-3, -1, 0, 2]),
        ([7, 7, 7], [7, 7, 7]),
    ],
)
def test_bubble_sort(data, expected):
    """Позитивный тест функции сортировки пузырьком."""
    assert expected == bubble_sort(data)


def test_bubble_sort_does_not_modify_input_list():
    """Позитивная проверка функции на неизменяемость входных данных."""
    data = [3, 5, 1, 2]
    before = data.copy()
    result = bubble_sort(data)
    assert result == [1, 2, 3, 5]
    assert before == data
    assert result is not data


@pytest.mark.parametrize("size", [0, 1, 10, 100, 1_000, 10_000])
def test_bubble_sort_random_lists(size):
    """Позитивная проверка функции сортировки пузырьком на случайных наборах."""
    generator = random.Random(50)
    data = [generator.randint(-100, 100) for _ in range(size)]
    assert bubble_sort(data) == sorted(data)


@pytest.mark.parametrize(
    "data",
    [
        None,
        123,
        4.5,
        "123",
        (3, 2, 1),
        [1, "2", 3],
        [1, 2.5, 3],
        [True, 2, 3],
    ],
)
def test_bubble_sort_invalid_input(data):
    """Негативная проверка функции сортировки пузырьком при невалидных аргументах."""
    with pytest.raises(InvalidArgumentTypeError):
        bubble_sort(data)
