"""FizzBuzz examples using readable and compact implementations."""


def fizzbuzz_readable(limit: int = 100) -> list[str]:
    """Return classic FizzBuzz values from 1 through limit."""
    results: list[str] = []
    for number in range(1, limit + 1):
        if number % 15 == 0:
            results.append("FizzBuzz")
        elif number % 3 == 0:
            results.append("Fizz")
        elif number % 5 == 0:
            results.append("Buzz")
        else:
            results.append(str(number))
    return results


def fizzbuzzbazz_readable(limit: int = 100) -> list[str]:
    """Return FizzBuzzBazz values from 1 through limit."""
    results: list[str] = []
    for number in range(1, limit + 1):
        if number % 105 == 0:
            results.append("FizzBuzzBazz")
        elif number % 3 == 0 and number % 5 == 0:
            results.append("FizzBuzz")
        elif number % 3 == 0 and number % 7 == 0:
            results.append("FizzBazz")
        elif number % 5 == 0 and number % 7 == 0:
            results.append("BuzzBazz")
        elif number % 3 == 0:
            results.append("Fizz")
        elif number % 5 == 0:
            results.append("Buzz")
        elif number % 7 == 0:
            results.append("Bazz")
        else:
            results.append(str(number))
    return results


def fizzbuzz_comprehension(limit: int = 100) -> list[str]:
    """Return classic FizzBuzz using a compact comprehension."""
    return [
        "FizzBuzz"
        if number % 15 == 0
        else "Fizz"
        if number % 3 == 0
        else "Buzz"
        if number % 5 == 0
        else str(number)
        for number in range(1, limit + 1)
    ]


def fizzbuzzbazz_comprehension(limit: int = 100) -> list[str]:
    """Return FizzBuzzBazz using a compact comprehension."""
    rules = ((105, "FizzBuzzBazz"), (15, "FizzBuzz"), (21, "FizzBazz"),
             (35, "BuzzBazz"), (3, "Fizz"), (5, "Buzz"), (7, "Bazz"))
    return [
        next((text for divisor, text in rules if number % divisor == 0),
             str(number))
        for number in range(1, limit + 1)
    ]


if __name__ == "__main__":
    print("Classic FizzBuzz:")
    print("\n".join(fizzbuzz_readable()))
    print("\nFizzBuzzBazz:")
    print("\n".join(fizzbuzzbazz_readable()))
