"""Tests for math_utils module."""

import pytest
from freeman.math_utils import (
    clamp,
    factorial,
    fibonacci,
    gcd,
    is_prime,
    mean,
    median,
    standard_deviation,
)


class TestFactorial:
    def test_zero(self):
        assert factorial(0) == 1

    def test_positive(self):
        assert factorial(5) == 120

    def test_one(self):
        assert factorial(1) == 1

    def test_large(self):
        assert factorial(10) == 3628800

    def test_negative_raises(self):
        with pytest.raises(ValueError):
            factorial(-1)

    def test_type_error(self):
        with pytest.raises(TypeError):
            factorial(3.5)


class TestFibonacci:
    def test_one(self):
        assert fibonacci(1) == [0]

    def test_two(self):
        assert fibonacci(2) == [0, 1]

    def test_five(self):
        assert fibonacci(5) == [0, 1, 1, 2, 3]

    def test_zero_raises(self):
        with pytest.raises(ValueError):
            fibonacci(0)

    def test_negative_raises(self):
        with pytest.raises(ValueError):
            fibonacci(-3)

    def test_type_error(self):
        with pytest.raises(TypeError):
            fibonacci(2.5)


class TestIsPrime:
    def test_two_is_prime(self):
        assert is_prime(2) is True

    def test_three_is_prime(self):
        assert is_prime(3) is True

    def test_four_not_prime(self):
        assert is_prime(4) is False

    def test_large_prime(self):
        assert is_prime(97) is True

    def test_large_composite(self):
        assert is_prime(91) is False

    def test_one_not_prime(self):
        assert is_prime(1) is False

    def test_zero_not_prime(self):
        assert is_prime(0) is False

    def test_negative_not_prime(self):
        assert is_prime(-5) is False

    def test_even_not_prime(self):
        assert is_prime(100) is False

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_prime(7.0)


class TestGcd:
    def test_basic(self):
        assert gcd(12, 8) == 4

    def test_coprime(self):
        assert gcd(7, 13) == 1

    def test_same(self):
        assert gcd(5, 5) == 5

    def test_one_zero(self):
        assert gcd(0, 5) == 5

    def test_both_zero(self):
        assert gcd(0, 0) == 0

    def test_negative(self):
        assert gcd(-12, 8) == 4

    def test_type_error(self):
        with pytest.raises(TypeError):
            gcd(3.5, 2)


class TestMean:
    def test_simple(self):
        assert mean([1, 2, 3]) == 2.0

    def test_single(self):
        assert mean([5]) == 5.0

    def test_floats(self):
        assert mean([1.5, 2.5]) == 2.0

    def test_empty_raises(self):
        with pytest.raises(ValueError):
            mean([])


class TestMedian:
    def test_odd_count(self):
        assert median([3, 1, 2]) == 2

    def test_even_count(self):
        assert median([1, 2, 3, 4]) == 2.5

    def test_single(self):
        assert median([42]) == 42

    def test_empty_raises(self):
        with pytest.raises(ValueError):
            median([])


class TestStandardDeviation:
    def test_uniform(self):
        assert standard_deviation([5, 5, 5]) == 0.0

    def test_simple(self):
        result = standard_deviation([2, 4, 4, 4, 5, 5, 7, 9])
        assert round(result, 4) == 2.0

    def test_empty_raises(self):
        with pytest.raises(ValueError):
            standard_deviation([])


class TestClamp:
    def test_within_range(self):
        assert clamp(5, 0, 10) == 5

    def test_below_min(self):
        assert clamp(-5, 0, 10) == 0

    def test_above_max(self):
        assert clamp(15, 0, 10) == 10

    def test_at_boundary(self):
        assert clamp(0, 0, 10) == 0
        assert clamp(10, 0, 10) == 10

    def test_invalid_range_raises(self):
        with pytest.raises(ValueError):
            clamp(5, 10, 0)
