#!/usr/bin/env python3
"""Module for the Poisson distribution."""

_E = 2.718281828459045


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


class Poisson:
    """Represents a Poisson distribution."""

    def __init__(self, data=None, lambtha=1.):
        """Initialize a Poisson distribution.

        Args:
            data: List of data points used to estimate the distribution.
            lambtha: Expected number of occurrences in a given time frame.
        """
        if data is None:
            if lambtha <= 0:
                raise ValueError("lambtha must be a positive value")
            self.lambtha = float(lambtha)
        else:
            if not isinstance(data, list):
                raise TypeError("data must be a list")
            if len(data) < 2:
                raise ValueError("data must contain multiple values")
            self.lambtha = float(sum(data) / len(data))

    def pmf(self, k):
        """Calculate the PMF value for a given number of successes.

        Args:
            k: Number of successes.

        Returns:
            PMF value for k, or 0 if k is out of range.
        """
        k = int(k)
        if k < 0:
            return 0
        return (_E ** (-self.lambtha) * self.lambtha ** k
                / _factorial(k))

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
