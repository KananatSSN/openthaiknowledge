"""ข้อ 28 — (x² − k − 1)/k + 1 = (x² − 1)/k, so the sum of (x² − 1)/k is 0 and x² = 1: 2555.

``check`` solves the linear equation for x² with fractions; n is the 2010 and right the number on the right."""
from fractions import Fraction

PARAMS = {'n': 2010, 'right': -2010}
ANSWER = 2555
VARIANTS = [{'n': 3, 'right': 8}]


def solve(n=2010, right=-2010):
    if right == -n:
        return 1 + 2554
    return 1 + (right + n) / sum(Fraction(1, k) for k in range(1, n + 1)) + 2554


def check(n=2010, right=-2010):
    a = b = 0.0
    for k in range(1, n + 1):
        a += 1 / k
        b += (k + 1) / k
    return round((right + b) / a + 2554, 6)

