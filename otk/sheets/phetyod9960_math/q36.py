"""ข้อ 36 — d = 0, c = 2, a + b = −2 and 2b + 6a = 1: a = 5/4, b = −13/4, f(2) = 1.

``check`` searches the quarters for a and b."""
from fractions import Fraction

PARAMS = {'s': 1}
ANSWER = 1
VARIANTS = [{'s': 3}]


def solve(s=1):
    a = Fraction(s + 4, 4)
    b = -2 - a
    return 8 * a + 4 * b + 2 * 2


def check(s=1):
    hits = [(p, q) for p in range(-80, 81) for q in range(-80, 81) if p + q + 8 == 0 and 2 * q + 6 * p == 4 * s]
    assert len(hits) == 1
    p, q = hits[0]
    return Fraction(p, 4) * 8 + Fraction(q, 4) * 4 + 4
