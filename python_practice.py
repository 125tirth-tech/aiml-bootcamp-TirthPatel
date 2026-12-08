"""String, list, statistics, and error-handling practice functions."""

from collections import Counter


def reverse_words(sentence: str) -> str:
    """Return a sentence with its words in reverse order."""
    return " ".join(sentence.split()[::-1])


def count_words(sentence: str) -> dict[str, int]:
    """Return a dictionary containing the count of each word."""
    counts: dict[str, int] = {}
    for word in sentence.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return counts


def count_words_with_counter(sentence: str) -> Counter[str]:
    """Return word counts using the standard-library Counter class."""
    return Counter(sentence.lower().split())


def double_even_numbers(numbers: list[int]) -> list[int]:
    """Return even numbers doubled while preserving their original order."""
    return [number * 2 for number in numbers if number % 2 == 0]


def unique_sorted(items: list[int]) -> list[int]:
    """Return the unique items from a list in ascending order."""
    return sorted(set(items))


def is_palindrome(word: str) -> bool:
    """Return whether a word reads the same forwards and backwards."""
    normalized = word.lower()
    return normalized == normalized[::-1]


def calculate_stats(numbers: list[float]) -> dict[str, float | int | str]:
    """Return min, max, mean, and count, or an error for an empty list."""
    if not numbers:
        return {"error": "empty list"}
    return {
        "min": min(numbers),
        "max": max(numbers),
        "mean": sum(numbers) / len(numbers),
        "count": len(numbers),
    }


def safe_divide(a: float, b: float) -> float | str:
    """Divide two numbers, returning a clear message for division by zero."""
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: cannot divide by zero"


def find_primes(limit: int) -> list[int]:
    """Return all prime numbers less than or equal to limit."""
    if limit < 2:
        return []

    primes: list[int] = []
    for number in range(2, limit + 1):
        for divisor in range(2, int(number ** 0.5) + 1):
            if number % divisor == 0:
                break
        else:
            primes.append(number)
    return primes
