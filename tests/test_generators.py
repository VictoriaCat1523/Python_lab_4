import pytest

from algorithm_lab.generators import (
    generate_duplicates,
    generate_nearly_sorted,
    generate_random,
    generate_reversed,
    generate_sorted,
)

GENERATORS = [
    generate_random,
    generate_sorted,
    generate_reversed,
    generate_nearly_sorted,
    generate_duplicates,
]


@pytest.mark.parametrize("generator", GENERATORS)
def test_sizes(generator):
    assert generator(0, seed=42) == []
    assert len(generator(1, seed=42)) == 1
    assert len(generator(100, seed=42)) == 100


@pytest.mark.parametrize("generator", GENERATORS)
def test_same_seed(generator):
    assert generator(100, seed=42) == generator(100, seed=42)


def test_sorted():
    assert generate_sorted(5) == [0, 1, 2, 3, 4]


def test_reversed():
    assert generate_reversed(5) == [4, 3, 2, 1, 0]


def test_nearly_sorted():
    numbers = generate_nearly_sorted(100, seed=42)
    assert sorted(numbers) == list(range(100))
    assert numbers != list(range(100))


def test_duplicates():
    numbers = generate_duplicates(100, seed=42)
    assert len(set(numbers)) < len(numbers)


@pytest.mark.parametrize("generator", GENERATORS)
def test_wrong_size(generator):
    with pytest.raises(ValueError):
        generator(-1)
    with pytest.raises(TypeError):
        generator("10")
