import pytest

from algorithm_lab.stack import Stack


def test_new_stack_is_empty():
    stack = Stack()
    assert len(stack) == 0
    assert not stack


def test_push_pop_peek():
    stack = Stack()
    stack.push(10)
    stack.push(20)

    assert len(stack) == 2
    assert bool(stack)
    assert stack.peek() == 20
    assert len(stack) == 2
    assert stack.pop() == 20
    assert stack.pop() == 10
    assert not stack


def test_empty_stack_errors():
    stack = Stack()
    with pytest.raises(IndexError, match="Стек пуст"):
        stack.pop()
    with pytest.raises(IndexError, match="Стек пуст"):
        stack.peek()
