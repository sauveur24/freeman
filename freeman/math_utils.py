"""Mathematical utility functions."""

import math
from typing import List


def factorial(n: int) -> int:
    """Compute the factorial of a non-negative integer."""
    if not isinstance(n, int):
        raise TypeError("Input must be an integer")
    if n < 0:
        raise ValueError("Input must be non-negative")
    if n == 0:
        return 1
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


def fibonacci(n: int) -> List[int]:
    """Return the first n Fibonacci numbers."""
    if not isinstance(n, int):
        raise TypeError("Input must be an integer")
    if n <= 0:
        raise ValueError("Input must be positive")
    if n == 1:
        return [0]
    sequence = [0, 1]
    for _ in range(2, n):
        sequence.append(sequence[-1] + sequence[-2])
    return sequence


def is_prime(n: int) -> bool:
    """Check if a number is prime."""
    if not isinstance(n, int):
        raise TypeError("Input must be an integer")
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True


def gcd(a: int, b: int) -> int:
    """Compute the greatest common divisor of two integers."""
    if not isinstance(a, int) or not isinstance(b, int):
        raise TypeError("Inputs must be integers")
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def mean(numbers: List[float]) -> float:
    """Compute the arithmetic mean of a list of numbers."""
    if not numbers:
        raise ValueError("List must not be empty")
    return sum(numbers) / len(numbers)


def median(numbers: List[float]) -> float:
    """Compute the median of a list of numbers."""
    if not numbers:
        raise ValueError("List must not be empty")
    sorted_nums = sorted(numbers)
    n = len(sorted_nums)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_nums[mid - 1] + sorted_nums[mid]) / 2
    return sorted_nums[mid]


def standard_deviation(numbers: List[float]) -> float:
    """Compute the population standard deviation."""
    if not numbers:
        raise ValueError("List must not be empty")
    avg = mean(numbers)
    variance = sum((x - avg) ** 2 for x in numbers) / len(numbers)
    return math.sqrt(variance)


def clamp(value: float, min_val: float, max_val: float) -> float:
    """Clamp a value to be within [min_val, max_val]."""
    if min_val > max_val:
        raise ValueError("min_val must be <= max_val")
    return max(min_val, min(value, max_val))
