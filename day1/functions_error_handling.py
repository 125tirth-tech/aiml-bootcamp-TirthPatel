
def calculate_stats(numbers: list[float]) -> dict:
    """
    Calculate minimum, maximum, mean, and count
    for a list of numbers.
    """

    if not numbers:
        return {"error": "Cannot calculate statistics for an empty list"}

    return {
        "min": min(numbers),
        "max": max(numbers),
        "mean": sum(numbers) / len(numbers),
        "count": len(numbers)
    }


# Testing
print(calculate_stats([10, 20, 30, 40, 50]))
print(calculate_stats([]))



def safe_divide(a: float, b: float) -> float | None:
    """
    Divide a by b safely.
    Return None if division by zero occurs.
    """

    try:
        return a / b

    except ZeroDivisionError:
        return None


# Testing
print(safe_divide(10, 2))
print(safe_divide(10, 0))
print(safe_divide(100, 5))

def greet(name: str = "Student") -> str:
    """Return a greeting for the specified person."""
    return f"Hello, {name}!"


print(greet())
print(greet("Tirth"))



# TASK 06 - Functions, Defaults and Error Handling


def calculate_stats(numbers: list[float]) -> dict:
    """
    Calculate min, max, mean and count
    of a list of numbers.
    """

    if not numbers:
        return {
            "error": "Cannot calculate statistics for an empty list"
        }

    return {
        "min": min(numbers),
        "max": max(numbers),
        "mean": sum(numbers) / len(numbers),
        "count": len(numbers)
    }


def safe_divide(a: float, b: float) -> float | None:
    """
    Divide two numbers safely.
    Return None if division by zero occurs.
    """

    try:
        return a / b

    except ZeroDivisionError:
        return None


def greet(name: str = "Student") -> str:
    """Return a greeting using the provided name."""
    return f"Hello, {name}!"


# TESTING

print("Statistics:")
print(calculate_stats([10, 20, 30, 40, 50]))

print("\nEmpty list:")
print(calculate_stats([]))

print("\nSafe Division:")
print(safe_divide(10, 2))
print(safe_divide(10, 0))

print("\nDefault Arguments:")
print(greet())
print(greet("tirth"))
