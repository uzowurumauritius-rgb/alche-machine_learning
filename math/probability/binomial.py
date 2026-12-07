#!/usr/bin/env python3
"""Module for the Binomial distribution."""


def _factorial(n):
    """Calculate the factorial of a non-negative integer.

    Args:
        n: Non-negative integer.

    Returns:
        Factorial of n.
    """
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


class Binomial:
    """Represents a Binomial distribution."""

    def __init__(self, data=None, n=1, p=0.5):
        """Initialize a Binomial distribution.

        Args:
            data: List of data points used to estimate the distribution.
            n: Number of Bernoulli trials.
            p: Probability of a "success".
        """
        if data is None:
            if n <= 0:
                raise ValueError("n must be a positive value")
            if p <= 0 or p >= 1:
                raise ValueError(
                    "p must be greater than 0 and less than 1")
            self.n = int(n)
            self.p = float(p)
        else:
            if not isinstance(data, list):
                raise TypeError("data must be a list")
            if len(data) < 2:
                raise ValueError("data must contain multiple values")
            mean = sum(data) / len(data)
            variance = sum((x - mean) ** 2 for x in data) / len(data)
            p_est = 1 - variance / mean
            n_est = mean / p_est
            self.n = int(round(n_est))
            self.p = float(mean / self.n)

    def pmf(self, k):
        """Calculate the PMF value for a given number of successes.

        Args:
            k: Number of successes.

        Returns:
            PMF value for k, or 0 if k is out of range.
        """
        k = int(k)
        if k < 0 or k > self.n:
            return 0
        combinations = (_factorial(self.n)
                        / (_factorial(k) * _factorial(self.n - k)))
        return combinations * self.p ** k * (1 - self.p) ** (self.n - k)

    def cdf(self, k):
        """Calculate the CDF value for a given number of successes.

        Args:
            k: Number of successes.

        Returns:
            CDF value for k, or 0 if k is out of range.
        """
        k = int(k)
        if k < 0:
            return 0
        return sum(self.pmf(i) for i in range(k + 1))
