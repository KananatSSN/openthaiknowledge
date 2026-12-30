"""ข้อ 20 — AF : AC = AB : AD = AC : AE, so AE = 81/5 and CE = 36/5.

``check`` uses coordinates; f is the 4."""
from fractions import Fraction

PARAMS = {'f': 4}
ANSWER = 31
VARIANTS = [{'f': 3}]


def solve(f=4):
    ce = Fraction((5 + f) ** 2, 5) - 5 - f
    return ce.numerator - ce.denominator


def check(f=4):
    # A = (0, 0), E direction (1, 0), D direction (0, 1), AB = 1
    F, C = 5, 5 + f
    D = Fraction(C, F)                      # DC is parallel to BF
    E = C * D                               # DE is parallel to BC
    ce = E - C
    return ce.numerator - ce.denominator

