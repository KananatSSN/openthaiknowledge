"""ข้อ 25 — (x − 1)² = 9 − √60 + √20 − √12 = (1 + √5 − √3)², so x = √3 − √5, x² − 8 = −√60 and x⁴ − 16x² = −4: 2562.

``check`` solves the equation numerically; c is the 2566."""
from math import sqrt

PARAMS = {'c': 2566}
ANSWER = 2562
VARIANTS = [{'c': 2570}]


def solve(c=2566):
    return 60 - 64 + c


def check(c=2566):
    x = 1 - sqrt(9 - sqrt(60) + sqrt(20) - sqrt(12))
    assert x < 0
    return round(x ** 4 - 16 * x * x + c, 6)
