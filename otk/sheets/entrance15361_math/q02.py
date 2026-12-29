"""ข้อ 2 — sin 2A = 2t/(1 + t²) with t = tan A = 1/n, and cot²B = 1/sin²B − 1 = m² − 1.

``check`` evaluates the inverse functions."""
from math import asin, atan, sin, tan

PARAMS = {'n': 2, 'm': 3}
ANSWER = 8.8
VARIANTS = [{'n': 3}, {'m': 2}]


def solve(n=2, m=3):
    return 2 * n / (n * n + 1) + m * m - 1


def check(n=2, m=3):
    return sin(2 * atan(1 / n)) + 1 / tan(asin(1 / m)) ** 2
