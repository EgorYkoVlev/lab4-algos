import random

from .errors import InvalidArgumentTypeError, InvalidArgumentValueError


def _validate_size(size: int) -> None:
    if type(size) is not int:
        raise InvalidArgumentTypeError("размер набора должен быть целым числом")
    if size < 0:
        raise InvalidArgumentValueError("размер набора не может быть отрицательным")


def _validate_seed(seed: int | None) -> None:
    if seed is not None and type(seed) is not int:
        raise InvalidArgumentTypeError("seed должен быть целым числом или None")


def _validate_swaps(swaps: int | None) -> None:
    if swaps is not None and type(swaps) is not int:
        raise InvalidArgumentTypeError("swaps должен быть целым числом или None")
    if swaps is not None and swaps < 0:
        raise InvalidArgumentValueError("swaps не может быть отрицательным")


def _validate_unique_count(unique_count: int) -> None:
    if type(unique_count) is not int:
        raise InvalidArgumentTypeError("unique должен быть целым числом")
    if unique_count <= 0:
        raise InvalidArgumentValueError("unique должен быть положительным")


def generate_random(size: int, seed: int | None = None) -> list[int]:
    """Генератор наборов со случайными числами в случайном порядке."""
    _validate_size(size)
    _validate_seed(seed)

    rng = random.Random(seed)
    result = [rng.randint(-size, size) for _ in range(size)]
    return result


def generate_sorted(size: int, seed: int | None = None) -> list[int]:
    """Генератор наборов с отсортированными по возрастанию числами."""
    _validate_size(size)
    _validate_seed(seed)

    rng = random.Random(seed)
    start_number = rng.randint(-size, size)
    result = [i + start_number for i in range(size)]
    return result


def generate_reversed(size: int, seed: int | None = None) -> list[int]:
    """Генератор наборов с отсортированными по убыванию числами."""
    _validate_size(size)
    _validate_seed(seed)

    rng = random.Random(seed)
    start_number = rng.randint(-size, size)
    result = [i + start_number for i in range(size - 1, -1, -1)]
    return result


def generate_almost_sorted(
    size: int, seed: int | None = None, swaps: int | None = None
) -> list[int]:
    """Генератор почти отсортированных наборов."""
    _validate_swaps(swaps)
    data = generate_sorted(size, seed)

    if size <= 1:
        return data
    if swaps is None:
        swaps = max(1, size // 100)

    rng = random.Random(seed)
    for _ in range(swaps):
        i, j = rng.sample(range(size), 2)
        data[j], data[i] = data[i], data[j]
    return data


def generate_duplicates(
    size: int, seed: int | None = None, unique_count: int = 10
) -> list[int]:
    """Генератор наборов с большим количеством дубликатов."""
    _validate_size(size)
    _validate_seed(seed)
    _validate_unique_count(unique_count)

    rng = random.Random(seed)
    unique_count = min(size, unique_count)
    unique_values = rng.sample(range(-size, size), unique_count)
    result = rng.choices(unique_values, k=size)
    return result
