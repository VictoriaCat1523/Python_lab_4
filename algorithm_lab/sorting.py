def bubble_sort(numbers):
    if not isinstance(numbers, list):
        raise TypeError("Ожидается список")

    result = numbers.copy()
    n = len(result)

    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        if not swapped:
            break

    return result


def quick_sort(numbers):
    if not isinstance(numbers, list):
        raise TypeError("Ожидается список")
    if len(numbers) <= 1:
        return numbers.copy()

    pivot = numbers[len(numbers) // 2]
    less = []
    equal = []
    greater = []

    for number in numbers:
        if number < pivot:
            less.append(number)
        elif number > pivot:
            greater.append(number)
        else:
            equal.append(number)

    return quick_sort(less) + equal + quick_sort(greater)
