#!/usr/bin/env python3
"""Module defining the MultiNormal class for multivariate normal models."""

import numpy as np


class MultiNormal:
    """Represents a Multivariate Normal distribution."""

    def __init__(self, data):
        """Initialize a MultiNormal distribution from a data set.

        Args:
            data (numpy.ndarray): 2D array of shape (d, n) containing the
                data set, where d is the number of dimensions and n is the
                number of data points.

        Raises:
            TypeError: If data is not a 2D numpy.ndarray.
            ValueError: If n is less than 2.
        """
        if not isinstance(data, np.ndarray) or data.ndim != 2:
            raise TypeError("data must be a 2D numpy.ndarray")
        n = data.shape[1]
        if n < 2:
            raise ValueError("data must contain multiple data points")

        self.mean = np.mean(data, axis=1, keepdims=True)
        centered = data - self.mean
        self.cov = np.matmul(centered, centered.T) / (n - 1)

    def pdf(self, x):
        """Calculate the PDF value at a given data point.

        Args:
            x (numpy.ndarray): Array of shape (d, 1) containing the data
                point whose PDF should be calculated.

        Raises:
            TypeError: If x is not a numpy.ndarray.
            ValueError: If x does not have shape (d, 1).

        Returns:
            float: The value of the PDF at x.
        """
        if type(x) is not np.ndarray:
            raise TypeError("x must be a numpy.ndarray")
        d = self.cov.shape[0]
        if len(x.shape) != 2 or x.shape != (d, 1):
            raise ValueError("x must have the shape ({}, 1)".format(d))

        diff = x - self.mean
        exponent = -0.5 * np.matmul(
            diff.T, np.linalg.solve(self.cov, diff)
        )[0, 0]
        if d < 300:
            det = np.linalg.det(self.cov)
            factor = ((2 * np.pi) ** d) * det
            if np.isfinite(factor) and factor > 0:
                return float((1.0 / np.sqrt(factor)) * np.exp(exponent))
        _, logdet = np.linalg.slogdet(self.cov)
        log_pdf = -0.5 * (d * np.log(2 * np.pi) + logdet) + exponent
        return float(np.exp(log_pdf))
