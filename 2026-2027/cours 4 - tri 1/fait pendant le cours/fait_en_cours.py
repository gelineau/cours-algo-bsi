from __future__ import annotations

import random
from time import perf_counter


def get_first_n_characters(text: str, n: int) -> str:
    return text[:n]


def double_list(numbers: list[int]) -> list[int]:
    result = []
    for number in numbers:
        result.append(number * 2)
    return result

    # return [number * 2 for number in numbers]


def first_zero_position(numbers: list[int]) -> int | None:
    for i in range(len(numbers)):
        if numbers[i] == 0:
            return i
    return None

    # for i, number in enumerate(numbers):
    #     if number == 0:
    #         return i
    # return None


def swap(numbers: list[int], i1: int, i2: int) -> None:
    numbers[i1], numbers[i2] = numbers[i2], numbers[i1]


def bubble_sort(data: list[int]) -> None:
    for step in range(len(data) - 1):
        has_swapped = False
        for i in range(len(data) - 1 - step):
            if data[i] > data[i + 1]:
                swap(data, i, i + 1)
                has_swapped = True
        if not has_swapped:
            return


def plot_bubble_sort_times() -> None:
    import matplotlib.pyplot as plt

    sizes = []
    times = []
    size = 1000

    while True:
        data = [random.randrange(size) for _ in range(size)]
        start = perf_counter()
        bubble_sort(data)
        elapsed = perf_counter() - start

        sizes.append(size)
        times.append(elapsed)
        print(f"{size} éléments : {elapsed:.3f} secondes")

        if elapsed > 35:
            break
        size = size * 3 // 2

    plt.plot(sizes, times, marker="o")
    plt.xlabel("Taille du tableau")
    plt.ylabel("Temps d'exécution (secondes)")
    plt.title("Temps d'exécution du tri à bulles")
    plt.grid()
    plt.show()


def find_index_of_minimum(data: list[int], start_index: int) -> int:
    """
    O(n)
    """
    value_minimum = data[start_index]
    index_minimum = start_index

    for index in range(start_index + 1, len(data)):
        if data[index] < value_minimum:
            value_minimum = data[index]
            index_minimum = index
    return index_minimum


def selection_sort(data: list[int]):
    """O(n2)"""
    for step in range(len(data) - 1):
        index_minimum = find_index_of_minimum(data, step)
        swap(data, index_minimum, step)


numbers = [8, 1, 9, 6, 4]
bubble_sort(numbers)
print(numbers)
