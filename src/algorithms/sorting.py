from .errors import InvalidArgumentTypeError


def bubble_sort(data: list[int]) -> list[int]:
    """Функция с алгоритмом сортировки списка с целыми числами"""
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
