"""ข้อ 28 — 5a + 4b = 9x, so p = 9/5 and q = −4/5.

``check`` finds p and q from two classes; w is the factor 1 of q in the sum."""
from fractions import Fraction

PARAMS = {'w': 1}
ANSWER = 1
VARIANTS = [{'w': 2}]


def solve(w=1):
    return Fraction(9, 5) - w * Fraction(4, 5)


def check(w=1):
    mean = lambda a, b: Fraction(sum([a] * 5 + [b] * 4), 9)
    p = 9 / mean(9, 0)                           # b = 0
    q = -p * mean(0, 9) / 9                      # a = 0
    assert p * mean(7, 3) + q * 3 == 7
    return p + w * q

