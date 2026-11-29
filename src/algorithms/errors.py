class AlgorithmError(Exception):
    pass


class InvalidArgumentTypeError(AlgorithmError):
    """Передача невалидных аргументов в функцию."""


class EmptyStackError(AlgorithmError):
    """Операция над пустым стеком."""
