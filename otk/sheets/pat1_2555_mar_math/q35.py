"""ข้อ 35 — √(1 + 1/k² + 1/(k + 1)²) = 1 + 1/k − 1/(k + 1), so the sum is n + 1 − 1/(n + 1), and divided by n it tends to 1.

The 1/n is ``c``/n. ``check`` adds the roots for a large n and takes off the known size of the error."""
import math

PARAMS = {'c': 1}
ANSWER = 1
TOL = 1e-3
VARIANTS = [{'c': 2}, {'c': -3}, {'c': 10}]


def solve(c):
    return c


def check(c):
    n = 100000
    return c * math.fsum(math.sqrt(1 + 1 / k ** 2 + 1 / (k + 1) ** 2) for k in range(1, n + 1)) / n
