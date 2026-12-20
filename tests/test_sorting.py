import pytest

from algorithm_lab.sorting import bubble_sort, quick_sort


@pytest.mark.parametrize("sort_function", [bubble_sort, quick_sort])
@pytest.mark.parametrize("numbers", [
    [],
    [7],
    [1, 2, 3, 4],
    [4, 3, 2, 1],
    [5, 1, 5, 3, 1],
    [-3, 0, -10, 2, -3],
])
def test_sorting(sort_function, numbers):
    original = numbers.copy()
    result = sort_function(numbers)

    assert result == sorted(original)
    assert numbers == original
    assert result is not numbers


@pytest.mark.parametrize("sort_function", [bubble_sort, quick_sort])
def test_wrong_type(sort_function):
    with pytest.raises(TypeError):
        sort_function(None)
    with pytest.raises(TypeError):
        sort_function("321")
