import random


def check_size(size):
    if not isinstance(size, int) or isinstance(size, bool):
        raise TypeError("Размер должен быть целым числом")
    if size < 0:
        raise ValueError("Размер не может быть отрицательным")


def generate_random(size, seed=None):
    check_size(size)
    rng = random.Random(seed)
    return [rng.randint(-size, size) for _ in range(size)]


def generate_sorted(size, seed=None):
    check_size(size)
    return list(range(size))


def generate_reversed(size, seed=None):
    check_size(size)
    return list(range(size - 1, -1, -1))


def generate_nearly_sorted(size, seed=None):
    check_size(size)
    result = list(range(size))
    if size < 2:
        return result

    rng = random.Random(seed)
    swaps = max(1, size // 20)
    for _ in range(swaps):
        i = rng.randrange(size - 1)
        result[i], result[i + 1] = result[i + 1], result[i]

    return result


def generate_duplicates(size, seed=None):
    check_size(size)
    rng = random.Random(seed)
    return [rng.randint(-5, 5) for _ in range(size)]
