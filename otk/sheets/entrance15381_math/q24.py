"""ข้อ 24 — t + 1/t = 2 only at t = 1, so y = x; x² − x = 20 gives 5, and log₂(2 · 32) = 6.

``check`` tries whole x and tests the first equation."""
from math import log

PARAMS = {'c': 20}
ANSWER = 6
VARIANTS = [{'c': 12}, {'c': 42}]


def solve(c=20):
    return (1 + (1 + 4 * c) ** 0.5) / 2 + 1


def check(c=20):
    for k in range(5, 400):
        x = k / 4
        y = x * x - c
        if y > 0 and y != 1 and abs(log(x) / log(y) + log(y) / log(x) - 2) < 1e-9:
            return round(log(2 ** x + 2 ** y) / log(2), 9)
