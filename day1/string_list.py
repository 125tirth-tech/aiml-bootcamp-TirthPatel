"""TASK 05 - String and list manipulation functions."""

from typing import Any


def reverse_words(sentence: str) -> str:
    """Return a sentence with its words in reverse order."""
    words = sentence.split()
    return " ".join(words[::-1])


def word_count(sentence: str) -> dict[str, int]:
    """Return a dictionary mapping each lowercased word to its frequency."""
    count: dict[str, int] = {}
    for word in sentence.lower().split():
        count[word] = count.get(word, 0) + 1
    return count


def even_double(nums: list[int]) -> list[int]:
    """Return only the even numbers from nums, each doubled."""
    return [x * 2 for x in nums if x % 2 == 0]


def unique_sorted(items: list[Any]) -> list[Any]:
    """Return the unique items from a list in sorted order."""
    return sorted(set(items))


def is_palindrome(word: str) -> bool:
    """Return whether word reads the same forwards and backwards."""
    normalized = word.lower()
    return normalized == normalized[::-1]


if __name__ == "__main__":
    print("1. Reverse words:")
    print(reverse_words("the cat sat"))

    print("\n2. Word count:")
    print(word_count("python is easy and python is powerful"))

    print("\n3. Even numbers doubled:")
    print(even_double([1, 2, 3, 4, 5, 6, 7, 8]))

    print("\n4. Unique sorted items:")
    print(unique_sorted([5, 2, 8, 2, 1, 5, 9, 1]))

    print("\n5. Palindrome:")
    print(is_palindrome("madam"))
    print(is_palindrome("hello"))
