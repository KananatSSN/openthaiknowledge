"""ข้อ 16 — f(x) = 5x ln 2 + 4x² ln 5, so f′(1) − f″(1) = 5 ln 2 + 8 ln 5 − 8 ln 5.

``check`` takes differences, which are exact for a quadratic."""
from math import log

PARAMS = {'a': 5}
ANSWER = 5 * log(2)
VARIANTS = [{'a': 3}]


def solve(a=5):
    return a * log(2)


def check(a=5):
    def f(x):
        return log(2 ** (a * x) * 5 ** (4 * x * x))
    h = 0.5
    return (f(1 + h) - f(1 - h)) / (2 * h) - (f(1 + h) - 2 * f(1) + f(1 - h)) / h ** 2
