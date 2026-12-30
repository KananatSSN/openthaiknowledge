"""ข้อ 21 — The first figure needs 8 matches and each further one 6.

``check`` lays the matches on a grid; m is the 140 matches."""
from fractions import Fraction

PARAMS = {'m': 140}
ANSWER = 23
VARIANTS = [{'m': 98}]


def solve(m=140):
    return Fraction(m - 8, 6) + 1


def check(m=140):
    used, n = set(), 0
    while len(used) < m:
        x = 2 * n
        p = ((x + 1, 2), (x + 2, 1), (x + 3, 0), (x + 2, -1), (x + 1, -2), (x, -1), (x + 1, 0), (x, 1))
        used |= {frozenset((a, b)) for a, b in zip(p, p[1:] + p[:1])}
        n += 1
    return n if len(used) == m else None

