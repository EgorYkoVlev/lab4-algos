import random

import pytest

from algorithms.errors import InvalidArgumentTypeError
from algorithms.sorting import bubble_sort, merge_sort

pytestmark = pytest.mark.parametrize("sort_func", [bubble_sort, merge_sort])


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
def test_sorting_funcs(sort_func, data, expected):
    """Позитивный тест функций сортировки."""
    assert expected == sort_func(data)


def test_sorting_funcs_did_not_modify_input_list(sort_func):
    """Позитивная проверка функций на неизменяемость входных данных."""
    data = [3, 5, 1, 2]
    before = data.copy()
    result = sort_func(data)
    assert result == [1, 2, 3, 5]
    assert before == data
    assert result is not data


@pytest.mark.parametrize("size", [0, 1, 10, 100, 1_000, 10_000])
def test_sorting_funcs_random_lists(sort_func, size):
    """Позитивная проверка функций сортировки на случайных наборах."""
    generator = random.Random(50)
    data = [generator.randint(-100, 100) for _ in range(size)]
    assert sort_func(data) == sorted(data)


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
def test_sorting_funcs_invalid_input(sort_func, data):
    """Негативная проверка функций сортировки при невалидных аргументах."""
    with pytest.raises(InvalidArgumentTypeError):
        sort_func(data)
