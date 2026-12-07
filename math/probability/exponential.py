#!/usr/bin/env python3
"""Module for the Exponential distribution."""

import math

import numpy as np


class Exponential:
    """Represents an Exponential distribution."""

    def __init__(self, data=None, lambtha=1.):
        """Initialize an Exponential distribution.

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
            self.lambtha = float(1 / np.mean(data))

    def pdf(self, x):
        """Calculate the PDF value for a given time period.

        Args:
            x: Time period.

        Returns:
            PDF value for x, or 0 if x is out of range.
        """
        if x < 0:
            return 0
        return self.lambtha * math.exp(-self.lambtha * x)

    def cdf(self, x):
        """Calculate the CDF value for a given time period.

        Args:
            x: Time period.

        Returns:
            CDF value for x, or 0 if x is out of range.
        """
        if x < 0:
            return 0
        return 1 - math.exp(-self.lambtha * x)
