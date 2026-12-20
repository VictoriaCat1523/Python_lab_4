import pytest

from algorithm_lab.benchmark import measure_sort
from algorithm_lab.sorting import bubble_sort, quick_sort


@pytest.mark.parametrize("sort_function", [bubble_sort, quick_sort])
def test_measure_sort(sort_function):
    numbers = [3, 1, 2]
    elapsed = measure_sort(sort_function, numbers, repeats=5)

    assert elapsed >= 0
    assert numbers == [3, 1, 2]


def test_invalid_repeat_count():
    with pytest.raises(ValueError):
        measure_sort(bubble_sort, [1, 2, 3], repeats=0)
