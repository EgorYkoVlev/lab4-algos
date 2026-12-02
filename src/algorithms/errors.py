class AlgorithmError(Exception):
    pass


class InvalidArgumentTypeError(AlgorithmError):
    """Передача аргументов невалидных типов в функцию."""


class InvalidArgumentValueError(AlgorithmError):
    """Передача аргументов невалидных значений в функцию."""


class EmptyStackError(AlgorithmError):
    """Операция над пустым стеком."""
