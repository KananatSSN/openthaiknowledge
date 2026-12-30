"""ข้อ 25 — (x + 1)² = 9 + √60 + √20 + √12 = (1 + √3 + √5)², so x = √3 + √5, x² − 8 = √60 and x⁴ − 16x² = −4: 2019.

``check`` solves the equation numerically; c is the 2023."""
from math import sqrt

PARAMS = {'c': 2023}
ANSWER = 2019
VARIANTS = [{'c': 2566}]


def solve(c=2023):
    return 60 - 64 + c


def check(c=2023):
    x = sqrt(9 + sqrt(60) + sqrt(20) + sqrt(12)) - 1
    return round(x ** 4 - 16 * x * x + c, 6)

