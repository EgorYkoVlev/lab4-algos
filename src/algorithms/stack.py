from .errors import EmptyStackError, InvalidArgumentTypeError


class Stack:
    """Стек целых чисел, работающий по принципу LIFO."""

    def __init__(self):
        self._stack: list[int] = []

    def push(self, data) -> None:
        """Добавляет элемент в конец стека."""
        if type(data) is not int:
            raise InvalidArgumentTypeError("стек хранит только целые числа")

        self._stack.append(data)

    def pop(self) -> int:
        """Удаляет и возвращает последний элемент стека."""
        if self.is_empty():
            raise EmptyStackError("стек пуст, элемент не может быть извлечён")

        return self._stack.pop()

    def top(self) -> int:
        """Возвращает последний элемент стека без его удаления."""
        if self.is_empty():
            raise EmptyStackError("стек пуст, элемент не может быть просмотрен")

        return self._stack[-1]

    def is_empty(self) -> bool:
        """Метод проверки стека на пустоту."""
        return len(self) == 0

    def __len__(self) -> int:
        return len(self._stack)

    def __bool__(self) -> bool:
        return not self.is_empty()
