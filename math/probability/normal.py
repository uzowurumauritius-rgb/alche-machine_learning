#!/usr/bin/env python3
"""Module for the Normal distribution."""

import math

import numpy as np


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
            self.mean = float(np.mean(data))
            self.stddev = float(np.std(data))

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
        return (math.exp(-(z ** 2) / 2)
                / (self.stddev * math.sqrt(2 * math.pi)))

    def cdf(self, x):
        """Calculate the CDF value for a given x-value.

        Args:
            x: X-value.

        Returns:
            CDF value for x.
        """
        return 0.5 * (1 + math.erf((x - self.mean)
                                   / (self.stddev * math.sqrt(2))))
