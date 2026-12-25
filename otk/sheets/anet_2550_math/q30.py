"""ข้อ 30 — the difference is −(1/(x − 1))·(x − 1)/(x − 2) = 1/(2 − x), which tends to 1.

In general it is 1/(1 − x) − (k − 1)/(x² − (k + 1)x + k), with ``k`` = 2. ``check`` puts in x close to 1."""
from fractions import Fraction

PARAMS = {'k': 2}
ANSWER = 1
TOL = 1e-6
VARIANTS = [{'k': 3}, {'k': 5}, {'k': -1}]


def solve(k):
    return Fraction(1, k - 1)


def check(k):
    f = lambda x: 1 / (1 - x) - Fraction(k - 1) / (k - (k + 1) * x + x * x)
    e = Fraction(1, 10000)
    return (f(1 + e) + f(1 - e)) / 2
