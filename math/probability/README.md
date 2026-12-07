# ALCHE Machine Learning - Probability

This directory contains solutions for the **Probability** project in the **Mathematics for Machine Learning** module at ALCHE / Holberton School.

## Tasks

| File | Description |
| --- | --- |
| `poisson.py` | Poisson distribution: initialization (`lambtha`), PMF, and CDF |
| `exponential.py` | Exponential distribution: initialization (`lambtha`), PDF, and CDF |
| `normal.py` | Normal distribution: initialization (`mean`/`stddev`), z-score, x-value, PDF, and CDF |
| `binomial.py` | Binomial distribution: initialization (`n`/`p`), PMF, and CDF |

## Usage

Each class can be initialized either from a list of data points or from
known distribution parameters:

```python
Poisson = __import__('poisson').Poisson
p = Poisson(lambtha=5)
print(p.pmf(9))
print(p.cdf(9))
```
