"""ข้อ 9 — 3.14 · (400 − 100).

``check`` adds thin rings; r is the inner radius."""
from fractions import Fraction

PARAMS = {'r': 10}
ANSWER = 942
VARIANTS = [{'r': 15}]


def solve(r=10):
    return Fraction(314, 100) * (400 - r * r)


def check(r=10):
    n = 1000
    w = (20 - r) / n
    return round(sum(2 * 3.14 * (r + (k + 0.5) * w) * w for k in range(n)), 6)

