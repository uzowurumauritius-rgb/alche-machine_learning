#!/usr/bin/env python3
"""Module for calculating the mean and covariance of a data set."""

import numpy as np


def mean_cov(X):
    """Calculate the mean and covariance matrix of a data set.

    Args:
        X (numpy.ndarray): 2D array of shape (n, d) containing the data set,
            where n is the number of data points and d is the number of
            dimensions in each data point.

    Raises:
        TypeError: If X is not a 2D numpy.ndarray.
        ValueError: If n is less than 2.

    Returns:
        tuple: (mean, cov) where mean is a numpy.ndarray of shape (1, d)
            and cov is a numpy.ndarray of shape (d, d).
    """
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        raise TypeError("X must be a 2D numpy.ndarray")
    n = X.shape[0]
    if n < 2:
        raise ValueError("X must contain multiple data points")

    mean = np.mean(X, axis=0, keepdims=True)
    centered = X - mean
    cov = np.matmul(centered.T, centered) / (n - 1)
    return mean, cov
