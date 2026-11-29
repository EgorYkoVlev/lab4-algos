from .errors import InvalidArgumentTypeError


def bubble_sort(data: list[int]) -> list[int]:
    """Функция с алгоритмом сортировки списка с целыми числами пузырьковым методом."""
    if not isinstance(data, list):
        raise InvalidArgumentTypeError("аргумент функции должен быть списком")
    if any(type(item) is not int for item in data):
        raise InvalidArgumentTypeError("элементы списка должны быть целыми числами")

    result = data.copy()
    length = len(data)
    for i in range(length - 1):
        swapped = False
        for j in range(length - i - 1):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        if not swapped:
            break

    return result


def merge_sort(data: list[int]) -> list[int]:
    """Функция с алгоритмом сортировки списка с целыми числами методом слияния, доступная пользователю и занимающаяся валидацией."""
    if not isinstance(data, list):
        raise InvalidArgumentTypeError("аргумент функции должен быть списком")
    if any(type(item) is not int for item in data):
        raise InvalidArgumentTypeError("элементы списка должны быть целыми числами")

    return _merge_sort(data)


def _merge_sort(data: list[int]) -> list[int]:
    """Основная функция с непосредственно с механизмом сортировки, недоступная пользователю."""
    length = len(data)
    if length <= 1:
        return data.copy()

    left = _merge_sort(data[: length // 2])
    right = _merge_sort(data[length // 2 :])
    left_index = right_index = 0
    result = []

    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            result.append(left[left_index])
            left_index += 1
        else:
            result.append(right[right_index])
            right_index += 1

    result.extend(left[left_index:])
    result.extend(right[right_index:])
    return result
