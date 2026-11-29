import pytest

from algorithms.errors import EmptyStackError, InvalidArgumentTypeError
from algorithms.stack import Stack


def test_empty_stack():
    """Позитивный тест проверки состояния пустого стука."""
    stack = Stack()

    assert len(stack) == 0
    assert stack.is_empty()
    assert not stack


def test_stack_push_top_pop_is_empty():
    """Позитивный тест проверки основных методов взаимодействия со стеком."""
    stack = Stack()
    stack.push(1)

    assert not stack.is_empty()
    assert len(stack) == 1
    assert stack.top() == 1
    assert stack.top() == 1
    assert len(stack) == 1
    assert stack.pop() == 1
    assert len(stack) == 0
    assert stack.is_empty()


def test_stack_lifo():
    """Позитивный тест проверки принципа LIFO"""
    stack = Stack()
    for value in [5, 10, 30]:
        stack.push(value)

    assert stack.pop() == 30
    assert stack.pop() == 10
    assert stack.pop() == 5


@pytest.mark.parametrize("method_name", ["pop", "top"])
def test_empty_stack_error(method_name):
    """Негативный тест операций над пустой структурой."""
    stack = Stack()
    method = getattr(stack, method_name)
    with pytest.raises(EmptyStackError):
        method()


@pytest.mark.parametrize("value", ["10", 2.5, None, True, False, []])
def test_invalid_type_push(value):
    """Негативный тест добавления в стек невалидных элементов."""
    stack = Stack()
    with pytest.raises(InvalidArgumentTypeError):
        stack.push(value)

    assert len(stack) == 0
