"""ข้อ 1 — √0.27 = 0.3√3.

``check`` computes in floating point; n is the 27 hundredths."""
from math import isqrt, sqrt

PARAMS = {'n': 27}
ANSWER = 30
VARIANTS = [{'n': 48}]


def solve(n=27):
    return 10 * isqrt(n // 3)


def check(n=27):
    return round(100 * sqrt(n / 100) / sqrt(3), 9)

