"""ข้อ 12 — Every fraction is 11 below its denominator, 1 − 11/n, so the largest denominator is nearest to 1: 56/67.

``check`` compares the distances from 1 crosswise; top holds the numerators."""
from fractions import Fraction

PARAMS = {'top': (12, 23, 34, 45, 56)}
ANSWER = Fraction(56, 67)
VARIANTS = [{'top': (12, 78, 34, 45, 56)}]


def solve(top=(12, 23, 34, 45, 56)):
    return Fraction(max(top), max(top) + 11)


def check(top=(12, 23, 34, 45, 56)):
    best = (0, 1)
    for a in top:
        p, q = best
        if abs(q - p) * (a + 11) > 11 * q:                  # |1 − p/q| > 11/(a + 11)
            best = (a, a + 11)
    return Fraction(*best)

