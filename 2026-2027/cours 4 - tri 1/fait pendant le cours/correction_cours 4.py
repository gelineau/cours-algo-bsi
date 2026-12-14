from __future__ import annotations


def get_first_n_characters(text: str, n: int) -> str:
    """Return the first n characters of the string."""
    return text[:n]


def double_list(numbers: list[int]) -> list[int]:
    """Return a new list with each element doubled."""
    doubled_numbers = []
    for number in numbers:
        doubled_numbers.append(number * 2)
    return doubled_numbers


def double_list_comprehension(numbers: list[int]) -> list[int]:
    """Return a new list with each element doubled using a list comprehension."""
    return [number * 2 for number in numbers]


def first_zero_position(numbers: list[int]) -> int | None:
    """Return the position of the first zero, or None if there is no zero."""
    for position in range(len(numbers)):
        if numbers[position] == 0:
            return position
    return None


def first_zero_position_enumerate(numbers: list[int]) -> int | None:
    """Return the position of the first zero using enumerate, or None if absent."""
    for position, number in enumerate(numbers):
        if number == 0:
            return position
    return None


print(get_first_n_characters("bonjour", 2))  # bo
print(double_list([2, 5, 8]))  # [4, 10, 16]
print(double_list_comprehension([2, 5, 8]))  # [4, 10, 16]
print(first_zero_position([6, 7, 0, 4]))  # 2
print(first_zero_position([6, 7, 4]))  # None
print(first_zero_position_enumerate([6, 7, 0, 4]))  # 2
print(first_zero_position_enumerate([6, 7, 4]))  # None
