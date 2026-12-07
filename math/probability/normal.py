#!/usr/bin/env python3
"""Module for the Normal distribution."""

_E = 2.718281828459045
_PI = 3.141592653589793
_SQRT_PI = _PI ** 0.5
_TWO_OVER_SQRT_PI = 2 / _SQRT_PI
_SQRT_2 = 2 ** 0.5
_SQRT_2_PI = (2 * _PI) ** 0.5


def _erf(x):
    """Calculate the error function of x.

    Args:
        x: Value.

    Returns:
        Error function value for x.
    """
    if x == 0:
        return 0.0
    sign = 1.0 if x > 0 else -1.0
    ax = abs(x)
    if ax <= 2.0:
        term = ax
        total = ax
        n = 1
        while n <= 200:
            term *= -(ax * ax) * (2 * n - 1) / (n * (2 * n + 1))
            total += term
            if abs(term) < 1e-18:
                break
            n += 1
        return sign * total * _TWO_OVER_SQRT_PI
    tiny = 1e-300
    b = ax * ax + 0.5
    c = 1 / tiny
    d = 1 / b
    h = d
    n = 1
    while n <= 500:
        an = -n * (n - 0.5)
        b += 2
        d = an * d + b
        if abs(d) < tiny:
            d = tiny
        c = b + an / c
        if abs(c) < tiny:
            c = tiny
        d = 1 / d
        delta = d * c
        h *= delta
        if abs(delta - 1) < 1e-15:
            break
        n += 1
    erfc = _E ** (-(ax * ax)) * ax / _SQRT_PI * h
    return sign * (1.0 - erfc)


class Normal:
    """Represents a Normal distribution."""

    def __init__(self, data=None, mean=0., stddev=1.):
        """Initialize a Normal distribution.

        Args:
            data: List of data points used to estimate the distribution.
            mean: Mean of the distribution.
            stddev: Standard deviation of the distribution.
        """
        if data is None:
            if stddev <= 0:
                raise ValueError("stddev must be a positive value")
            self.mean = float(mean)
            self.stddev = float(stddev)
        else:
            if not isinstance(data, list):
                raise TypeError("data must be a list")
            if len(data) < 2:
                raise ValueError("data must contain multiple values")
            self.mean = float(sum(data) / len(data))
            variance = sum((x - self.mean) ** 2 for x in data) / len(data)
            self.stddev = float(variance ** 0.5)

    def z_score(self, x):
        """Calculate the z-score of a given x-value.

        Args:
            x: X-value.

        Returns:
            Z-score of x.
        """
        return (x - self.mean) / self.stddev

    def x_value(self, z):
        """Calculate the x-value of a given z-score.

        Args:
            z: Z-score.

        Returns:
            X-value of z.
        """
        return self.mean + z * self.stddev

    def pdf(self, x):
        """Calculate the PDF value for a given x-value.

        Args:
            x: X-value.

        Returns:
            PDF value for x.
        """
        z = (x - self.mean) / self.stddev
        return _E ** (-(z ** 2) / 2) / (self.stddev * _SQRT_2_PI)

    def cdf(self, x):
        """Calculate the CDF value for a given x-value.

        Args:
            x: X-value.

        Returns:
            CDF value for x.
        """
        return 0.5 * (1 + _erf((x - self.mean)
                               / (self.stddev * _SQRT_2)))
