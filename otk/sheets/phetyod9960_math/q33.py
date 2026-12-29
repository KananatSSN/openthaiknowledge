"""ข้อ 33 — A = (3/2)/(1 − 3/4) = 6 and the roots −1, −2/3, 1/2 add to B = −7/6, so −2AB = 14.

``check`` adds the series and finds the roots among sixths."""
from fractions import Fraction

PARAMS = {'r': 3}
ANSWER = 14
VARIANTS = [{'r': 2}]


def solve(r=3):
    return -2 * Fraction(r, 2) / (1 - Fraction(r, 4)) * Fraction(-7, 6)


def check(r=3):
    A = sum(r ** k * 0.5 ** (2 * k - 1) for k in range(1, 200))
    roots = [Fraction(k, 6) for k in range(-60, 61) if 6 * k ** 3 + 42 * k ** 2 - 36 * k - 432 == 0]
    assert len(roots) == 3
    return -2 * A * float(sum(roots))
