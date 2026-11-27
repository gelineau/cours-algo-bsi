from __future__ import annotations
from pprint import pprint
import hashlib


def repeat_word(word: str, times: int) -> str:
    return word * times


def get_third_character(word: str) -> str:
    return word[2]


def get_extension(file_name: str) -> str:
    return file_name[-3:]


def count_e(text: str) -> int:
    count = 0
    for letter in text:
        if letter == "e":
            count += 1
    return count


def get_position_of_first_a(text: str) -> int | None:
    for i in range(len(text)):
        if text[i] == "a":
            return i

    return None


def get_position_of_first_a(text: str) -> int | None:
    for i, letter in enumerate(text):
        if letter == "a":
            return i

    return None


def get_last_letters(words: list[str]) -> list[str]:
    result = []
    for word in words:
        result.append(word[-1])
    return result

    # return [word[-1] for word in words]


#################################


# with open("Makefile") as my_file:
#     for line in my_file:
#         print(line[0])


def find_word_position(word_to_find: str, words: list[str]) -> int | None:
    for i in range(len(words)):
        if words[i] == word_to_find:
            return i
    return None


def find_word_position(word_to_find: str, words: list[str]) -> int | None:
    for i, word in enumerate(words):
        if word == word_to_find:
            return i
    return None


def make_combinations(string1: str, string2: str) -> list[str]:
    result = []
    for character1 in string1:
        for character2 in string2:
            result.append(character1 + character2)
    return result


def make_combinations(string1: str, string2: str) -> list[str]:
    return [character1 + character2 for character1 in string1 for character2 in string2]


print(make_combinations("abc", "DE"))


def summarize_file(path: str) -> list[list[str | int]]:
    result = []
    with open(path) as file:
        for line in file:
            character_nb = len(line)
            word_number = len(line.split())  # "h h kk" ["h", "h","kk"]
            md5 = hashlib.md5(line.encode("utf-8")).hexdigest()
            result.append([character_nb, word_number, md5])
            # result.append((a,b,c)) # tuple[int, int, str]
            # result.append({"length": a, "word_number": b, "md5": c})
    return result


def save_summary(summary: list[list[str | int]]):
    with open("summary.txt", "w") as file:
        for i, (length, word_number, md5) in enumerate(summary):
            # length = line_data[0]
            # word_number = line_data[1]
            # md5 = line_data[2]
            # length, word_number, md5 = line_data
            file.write(
                f"Line {i} contains {length} characters {word_number} words and md5={md5}\n"
            )


def has_common_line(file1: str, file2: str) -> bool:
    summary1 = summarize_file(file1)
    summary2 = summarize_file(file2)

    for data in summary1:
        md5 = data[0]
        for data2 in summary2:
            md5_2 = data2[0]
            if md5 == md5_2:
                return True
    return False


# list[str|int]
# {"length": 23, "word_number": 4, "md5": "a45hf...",}
summary = summarize_file("Makefile")


save_summary(summary)

summary2 = summarize_file("english.txt")


