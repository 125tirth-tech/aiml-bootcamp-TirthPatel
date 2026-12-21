## Task 04 - FizzBuzz Variants

Implemented:
- Welcome script using hello.py
- Classic FizzBuzz (1-100)
- FizzBuzzBazz (1-100)
- Readable if/elif implementation
- Compact list comprehension implementation

### Comparison

The if/elif implementation is easier to understand,
debug and maintain.

The comprehension implementation is shorter but
can become harder to understand when logic grows.

I prefer the readable implementation for long-term
maintenance.

## Task 05 - String and List Manipulation

Implemented in `string_list.py` (tested in `test_string_list.py`):
- `reverse_words(sentence)` — reverses a sentence word-by-word
- `word_count(sentence)` — counts word occurrences in a `dict` (case-insensitive)
- `even_double(nums)` — filters even numbers and doubles them with a list comprehension
- `unique_sorted(items)` — deduplicates with `set` and returns a sorted list
- `is_palindrome(word)` — checks palindromes case-insensitively with slicing

### Key Takeaways

- `word[::-1]` uses extended slicing (`[start:stop:step]`) with step `-1` to walk backwards from the end to the start, producing a reversed copy.
- A `dict` maps each word directly to its count via hash lookup (`O(1)` average) instead of linear searching (`O(n)`) in a list.
- A `set` is ideal when duplicates and order don't matter: deduplication, `O(1)` membership tests, and set math (`&`, `|`, `-`).
