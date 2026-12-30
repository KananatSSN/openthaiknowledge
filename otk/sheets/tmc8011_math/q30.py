"""ข้อ 30 — p(k)/p(k − 1) = (k − 10)(k − 23)/(k(k − 29)) > 1 exactly for k < 57.5, so p is largest at 57.

``check`` compares exact probabilities; marked is the number 4."""
from fractions import Fraction
from math import comb

PARAMS = {'marked': 4}
ANSWER = 57
VARIANTS = [{'marked': 3}]


def solve(marked=4):
    return 230 // marked


def check(marked=4):
    def p(k):
        return Fraction(comb(10, marked) * comb(k - 10, 23 - marked), comb(k, 23))
    return max(range(33, 400), key=p)
