"""ข้อ 46 — |p/q − 5/7| = |7p − 5q|/7q is least for |7p − 5q| = 1 with the largest q ≤ 99: 68/95, so 27.

The paper leaves out p/q ≠ 5/7, which is assumed here (otherwise 5/7 itself is closest). a/b is the
target and ``top`` the largest q. ``check`` compares every fraction."""
from fractions import Fraction

PARAMS = {'a': 5, 'b': 7, 'top': 99}
ANSWER = 27
VARIANTS = [{'top': 50}, {'a': 3}, {'a': 4, 'b': 9, 'top': 80}]


def solve(a=5, b=7, top=99):
    q = next(q for q in range(top, 7, -1) if a * q % b in (1, b - 1))
    p = (a * q + 1) // b
    return q - p


def check(a=5, b=7, top=99):
    t = Fraction(a, b)
    best = min((abs(Fraction(p, q) - t), q - p) for q in range(8, top + 1) for p in range(q + 1) if p * b != a * q)
    return best[1]
