def factorial(n):
    """Return n! using iterative multiplication."""
    if n < 0:
        raise ValueError("Negative numbers are not allowed.")

    result = 1
    for i in range(1, n + 1):
        result *= i

    return result

print(factorial(5))
