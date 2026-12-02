import random

import pytest

from algorithms.errors import InvalidArgumentTypeError, InvalidArgumentValueError
from algorithms.generators import (
    generate_random,
    generate_sorted,
    generate_reversed,
    generate_almost_sorted,
    generate_duplicates,
)

GENERATORS = [
    generate_random,
    generate_sorted,
    generate_reversed,
    generate_almost_sorted,
    generate_duplicates,
]


@pytest.mark.parametrize("generator", GENERATORS)
@pytest.mark.parametrize("size", [0, 1, 10, 100])
def test_generators_size_and_type(generator, size):
    """Позитивный тест на генерацию списков правильного размера с правильными типа данных элементов."""
    data = generator(size, seed=42)

    assert len(data) == size
    assert isinstance(data, list)
    assert all(type(item) is int for item in data)


@pytest.mark.parametrize("generator", GENERATORS)
def test_same_seed(generator):
    """Позитивный тест воспроизводимости генераторов при заданном seed."""
    first = generator(100, seed=42)
    second = generator(100, seed=42)

    assert first == second


@pytest.mark.parametrize("generator", GENERATORS)
def test_different_seeds(generator):
    """Позитивный тест различий наборов при разных заданных sedd."""
    first = generator(1000, seed=42)
    second = generator(1000, seed=43)

    assert first != second


@pytest.mark.parametrize("generator", GENERATORS)
def test_generator_does_not_depend_on_global_state_and_does_not_change_it(generator):
    """Позитивный тест того, что генерации не зависят от случайного глобального состояния и не изменяют его."""
    random.seed(30)
    state_before = random.getstate()
    first = generator(100, seed=42)
    assert random.getstate() == state_before

    random.seed(40)
    second = generator(100, seed=42)
    assert first == second


@pytest.mark.parametrize("size", [5, 10, 100, 500])
def test_random_generator_range(size):
    """Позитивный тест того, что случайный генератор возвращает список с элементами из диапазона [-size, size]."""
    data = generate_random(size, seed=42)

    assert all(-size <= number <= size for number in data)


def test_sorted_generator():
    """Позитивный тест, что генератор наборов с отсортированными по возрастанию числами работает корректно."""
    data = generate_sorted(100, seed=42)

    assert all(data[i] < data[i + 1] for i in range(len(data) - 1))


def test_reversed_generator():
    """Позитивный тест, что генератор наборов с отсортированными по убыванию числами работает корректно."""
    data = generate_reversed(100, seed=42)

    assert all(data[i] > data[i + 1] for i in range(len(data) - 1))


@pytest.mark.parametrize("swaps", [5, 10, 20, 50])
def test_almost_sorted_generator(swaps):
    """Позитивный тест генератора почти отсортированных наборов."""
    data = generate_almost_sorted(100, seed=42, swaps=swaps)

    assert sorted(data) == generate_sorted(100, seed=42)


@pytest.mark.parametrize("swaps", [5, 10, 20, 50])
def test_almost_sorted_generator_swaps(swaps):
    """Позитивный тест генератора почти отсортированных наборов на, то кол-во изменённых позиций не более (2 * swaps)."""
    size = 100
    data = generate_almost_sorted(size, seed=42, swaps=swaps)
    initial = generate_sorted(size, seed=42)

    swaped_count = sum(data[i] != initial[i] for i in range(size))

    assert swaped_count <= 2 * swaps


def test_almost_sorted_generator_zero_swap():
    """Позитивный тест генератора почти отсортированных наборов на, то при нуле обменов список остаётся отсортированным."""
    data = generate_almost_sorted(100, seed=42, swaps=0)

    assert data == generate_sorted(100, seed=42)


def test_almost_sorted_generator_one_swap():
    """Позитивный тест генератора почти отсортированных наборов на, то при одном обмене изменены ровно две позиции."""
    size = 20
    data = generate_almost_sorted(size, seed=42, swaps=1)
    initial = generate_sorted(size, seed=42)

    swaped_count = sum(data[i] != initial[i] for i in range(size))
    assert swaped_count == 2


def test_duplicates_generator():
    """Позитивный тест генератора наборов с большим кол-вом дубликатов на кол-во уникальных значений."""
    data = generate_duplicates(1000, seed=42, unique_count=5)

    assert len(data) == 1000
    assert len(set(data)) <= 5


def test_duplicates_generator_range():
    """Позитивный тест генератора наборов с большим кол-ом дубликатов на принадлежность чисел диапазону [-size, size)."""
    size = 100
    data = generate_duplicates(size, seed=42)

    assert all(-size <= item < size for item in data)


def test_duplicates_generator_single_unique():
    """Позитивный тест краевого случая с генератора с дубликатами с одним уникальным значением."""
    data = generate_duplicates(100, seed=42, unique_count=1)

    assert len(data) == 100
    assert len(set(data)) == 1


@pytest.mark.parametrize("generator", GENERATORS)
@pytest.mark.parametrize("size", [True, 2.5, None, "Not an integer"])
def test_generator_invalid_size_type(generator, size):
    """Негативный тест передачи в качестве размера набора не целого числа."""
    with pytest.raises(InvalidArgumentTypeError):
        generator(size)


@pytest.mark.parametrize("generator", GENERATORS)
@pytest.mark.parametrize("size", [-100, -10, -1])
def test_generator_invalid_size_value(generator, size):
    """Негативный тест передачи в качестве размера набора отрицательного целого числа."""
    with pytest.raises(InvalidArgumentValueError):
        generator(size)


@pytest.mark.parametrize("generator", GENERATORS)
@pytest.mark.parametrize("seed", [True, 2.5, "Not an integer"])
def test_generator_invalid_seed_type(generator, seed):
    """Негативный тест передачи в качестве seed не целого числа или None."""
    with pytest.raises(InvalidArgumentTypeError):
        generator(10, seed=seed)


@pytest.mark.parametrize("swaps", [True, 2.5, "Not an integer"])
def test_almost_sorted_generator_invalid_swaps_type(swaps):
    """Негативный тест передачи в качестве swaps не целого числа или None."""
    with pytest.raises(InvalidArgumentTypeError):
        generate_almost_sorted(100, swaps=swaps)


@pytest.mark.parametrize("swaps", [-100, -10, -1])
def test_almost_sorted_generator_invalid_swaps_value(swaps):
    """Негативный тест передачи в качестве swaps отрицательного целого числа."""
    with pytest.raises(InvalidArgumentValueError):
        generate_almost_sorted(100, swaps=swaps)


@pytest.mark.parametrize("generator", GENERATORS)
@pytest.mark.parametrize("unique_count", [True, 2.5, None, "Not an integer"])
def test_duplicates_generator_invalid_unique_count_type(generator, unique_count):
    """Негативный тест передачи в качестве unique_count не целого числа."""
    with pytest.raises(InvalidArgumentTypeError):
        generate_duplicates(100, unique_count=unique_count)


@pytest.mark.parametrize("generator", GENERATORS)
@pytest.mark.parametrize("unique_count", [-100, -10, -1, 0])
def test_duplicates_generator_invalid_unique_count_value(generator, unique_count):
    """Негативный тест передачи в качестве unique_count неположительного целого числа."""
    with pytest.raises(InvalidArgumentValueError):
        generate_duplicates(100, unique_count=unique_count)
