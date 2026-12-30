"""ข้อ 15 — DE is parallel to AB: 24 · 5/8 = 15.

``check`` uses coordinates; r is the pair 3 : 5."""
from fractions import Fraction

PARAMS = {'r': (3, 5)}
ANSWER = 15
VARIANTS = [{'r': (1, 3)}]


def solve(r=(3, 5)):
    return Fraction(24 * r[1], sum(r))


def check(r=(3, 5)):
    # A = (0, 0), B = (24, 0), C = (0, 10)
    t = Fraction(r[0], sum(r))
    D = (24 - 24 * t, 10 * t)
    return D[0]

