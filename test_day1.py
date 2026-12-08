"""Small checks for the Day 1 Python practice work."""

from fizzbuzz import fizzbuzz_readable, fizzbuzz_comprehension
from python_practice import (
    calculate_stats,
    count_words,
    double_even_numbers,
    find_primes,
    is_palindrome,
    reverse_words,
    safe_divide,
    unique_sorted,
)


def test_fizzbuzz() -> None:
    values = fizzbuzz_readable()
    comprehension = fizzbuzz_comprehension()
    assert values[14] == "FizzBuzz"
    assert values[2] == "Fizz"
    assert values[4] == "Buzz"
    assert values == comprehension


def test_practice_functions() -> None:
    assert reverse_words("the cat sat") == "sat cat the"
    assert count_words("one two one") == {"one": 2, "two": 1}
    assert double_even_numbers([1, 2, 3, 4]) == [4, 8]
    assert unique_sorted([3, 1, 3, 2, 1]) == [1, 2, 3]
    assert is_palindrome("Level")
    assert not is_palindrome("python")


def test_stats_and_error_handling() -> None:
    assert calculate_stats([]) == {"error": "empty list"}
    assert calculate_stats([1, 2, 3]) == {
        "min": 1,
        "max": 3,
        "mean": 2,
        "count": 3,
    }
    assert safe_divide(10, 2) == 5
    assert safe_divide(10, 0) == "Error: cannot divide by zero"


def test_primes() -> None:
    assert find_primes(10) == [2, 3, 5, 7]
