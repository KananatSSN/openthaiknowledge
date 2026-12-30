"""ข้อ 30 — p(k)/p(k − 1) = (k − 10)(k − 23)/((k − 27)k) ≥ 1 exactly when 6k ≤ 230, so k = 38.

``check`` compares the probabilities themselves; m is the 6 marked fish."""
from fractions import Fraction
from math import comb

PARAMS = {'m': 6}
ANSWER = 38
VARIANTS = [{'m': 7}]


def solve(m=6):
    return 230 // m


def check(m=6):
    return max(range(33 - m, 400), key=lambda k: Fraction(comb(10, m) * comb(k - 10, 23 - m), comb(k, 23)))
