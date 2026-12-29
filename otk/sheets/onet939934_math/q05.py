"""ข้อ 5 — Σx(x − 1) = 135 + 10 = 145, and 12² = 144.

``check`` compares squares of the options."""
from math import sqrt

PARAMS = {'squares': 135}
ANSWER = 12
VARIANTS = [{'squares': 190}]


def solve(squares=135):
    return round(sqrt(squares + 10))


def check(squares=135):
    t = squares - (-10)
    return next(n for n in range(100) if (2 * n + 1) ** 2 > 4 * t)      # t < (n + ½)²
