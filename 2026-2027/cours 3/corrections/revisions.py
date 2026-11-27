from __future__ import annotations


######################################
# 1. Function typing
# Add type hints to the parameters and the return value:
#   def function_name(param1: type1, param2: type2) -> return_type:
######################################


def repeat_word(word: str, times: int) -> str:
    return word * times


print(repeat_word("ha", 3))  # hahaha


######################################
# 2. Indexing
# Return the third character of a string.
# Indexes start at 0, negative indexes start from the end.
# Example: "voiture" => "i"
######################################


def get_third_character(text: str) -> str:
    return text[2]


print(get_third_character("voiture"))  # i


######################################
# 3. Slicing
# Return the last 3 characters of a file name (its extension).
# A slice never raises an IndexError, even if it is out of range.
# Example: "notes.txt" => "txt"
######################################


def get_extension(filename: str) -> str:
    return filename[-3:]


print(get_extension("notes.txt"))  # txt


######################################
# 4. Iterating over values
# Count the number of "e" in a string, without using .count().
# Example: "elephant" => 2
######################################


def count_e(text: str) -> int:
    count = 0
    for letter in text:
        if letter == "e":
            count += 1
    return count


print(count_e("elephant"))  # 2


######################################
# 5. Iterating over indexes
# Return the position of the first letter "a", or None if there is no "a".
# We need the position, so we iterate over indexes.
# Example: "banana" => 1, "kiwi" => None
######################################


def position_of_first_a(text: str) -> int | None:
    for i in range(len(text)):
        if text[i] == "a":
            return i
    return None


print(position_of_first_a("banana"))  # 1
print(position_of_first_a("kiwi"))  # None


######################################
# 6. Building a new list
# Return the list of the last character of each word.
# Example: ["cat", "dog", "bird"] => ["t", "g", "d"]
# With a loop, then (bonus) with a list comprehension.
######################################


def last_letters(words: list[str]) -> list[str]:
    result = []
    for word in words:
        result.append(word[-1])
    return result


def last_letters(words: list[str]) -> list[str]:
    return [word[-1] for word in words]


print(last_letters(["cat", "dog", "bird"]))  # ['t', 'g', 'd']
