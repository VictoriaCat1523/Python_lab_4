from pathlib import Path
from time import perf_counter

from algorithm_lab.generators import (
    generate_duplicates,
    generate_nearly_sorted,
    generate_random,
    generate_reversed,
    generate_sorted,
)
from algorithm_lab.sorting import bubble_sort, quick_sort

SIZES = [100, 1000, 10000]
REPEATS = 5
SEED = 42

GENERATORS = {
    "Случайный": generate_random,
    "Отсортированный": generate_sorted,
    "Обратный": generate_reversed,
    "Почти отсортированный": generate_nearly_sorted,
    "Много дубликатов": generate_duplicates,
}


def measure_sort(sort_function, numbers, repeats=REPEATS):
    """Возвращает среднее время сортировки в секундах."""
    if repeats < 1:
        raise ValueError("Повторов должно быть не меньше одного")

    times = []
    for _ in range(repeats):
        data = numbers.copy()
        start = perf_counter()
        sort_function(data)
        elapsed = perf_counter() - start
        times.append(elapsed)

    return sum(times) / len(times)


def run_benchmark():
    lines = [
        "# Результаты сравнения сортировок",
        "",
        f"Повторов: {REPEATS}. Seed: {SEED}. Время указано в секундах.",
        "",
        "| Размер | Набор данных | Bubble sort | Quick sort |",
        "|---:|---|---:|---:|",
    ]

    for size in SIZES:
        for name, generator in GENERATORS.items():
            numbers = generator(size, seed=SEED)
            bubble_time = measure_sort(bubble_sort, numbers)
            quick_time = measure_sort(quick_sort, numbers)
            lines.append(
                f"| {size} | {name} | {bubble_time:.6f} | {quick_time:.6f} |"
            )
            print(f"Готово: {name}, {size} элементов")

    report = "\n".join(lines) + "\n"
    Path("results.md").write_text(report, encoding="utf-8")
    print("\nОтчёт сохранён в results.md")


if __name__ == "__main__":
    run_benchmark()
