import pytest

from algorithm_lab.recursion import fibonacci_iterative, fibonacci_recursive


@pytest.mark.parametrize("n, expected", [
    (0, 0),
    (1, 1),
    (2, 1),
    (7, 13),
    (10, 55),
])
def test_fibonacci(n, expected):
    assert fibonacci_iterative(n) == expected
    assert fibonacci_recursive(n) == expected


def test_same_results():
    for n in range(15):
        assert fibonacci_iterative(n) == fibonacci_recursive(n)


@pytest.mark.parametrize("function", [fibonacci_iterative, fibonacci_recursive])
def test_negative_index(function):
    with pytest.raises(ValueError):
        function(-1)


@pytest.mark.parametrize("function", [fibonacci_iterative, fibonacci_recursive])
def test_wrong_type(function):
    with pytest.raises(TypeError):
        function("7")
    with pytest.raises(TypeError):
        function(3.5)
