from __future__ import annotations

import random


def swap(data: list[int], index1: int, index2: int):
    """
    O(1)
    """
    data[index1], data[index2] = data[index2], data[index1]


def insert_into_sorted_prefix(data: list[int], index_to_sort: int) -> None:
    """
    O(n)
    """
    while index_to_sort > 0 and data[index_to_sort - 1] > data[index_to_sort]:
        swap(data, index_to_sort - 1, index_to_sort)
        index_to_sort -= 1


def insert_into_sorted_prefix2(data: list[int], index_to_sort: int) -> None:
    """
    O(n)
    """
    for index_to_move in range(index_to_sort, 0, -1):
        if data[index_to_move - 1] <= data[index_to_move]:
            break
        swap(data, index_to_move - 1, index_to_move)


def insert_into_sorted_prefix3(data: list[int], index_to_sort: int) -> None:
    """
    Optimized version to avoid some value switches.

    O(n)
    """
    value_to_sort = data[index_to_sort]
    index_to_move = index_to_sort - 1
    while index_to_move >= 0 and data[index_to_move] > value_to_sort:
        data[index_to_move + 1] = data[index_to_move]
        index_to_move -= 1
    data[index_to_move + 1] = value_to_sort


def insertion_sort(data: list[int]) -> None:
    """
    O(n^2)
    """
    for index_to_sort in range(1, len(data)):
        insert_into_sorted_prefix(data, index_to_sort)


for data, index_to_sort, expected in (
    ([1, 4, 6, 9, 3], 4, [1, 3, 4, 6, 9]),
    ([2, 4, 1, 0], 2, [1, 2, 4, 0]),
):
    insert_into_sorted_prefix(data, index_to_sort)
    assert data == expected, f"{data=} {expected=}"

random.seed(42)
for _ in range(1000):
    input = [random.randrange(15) for _ in range(15)]
    expected = sorted(input)
    insertion_sort(input)
    assert input == expected, f"{input=} {expected=}"
print("OK")
