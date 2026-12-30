"""ข้อ 21 — 9a − 2 < 0, so k = 2/9.

``check`` looks for the largest a that still works; v is the 2."""
from fractions import Fraction

PARAMS = {'v': 2}
ANSWER = 8
VARIANTS = [{'v': 3}]


def solve(v=2):
    return Fraction(36 * v, 9)


def check(v=2):
    def four(a):
        xs = [i / 50 for i in range(-3000, 3001) if i]
        return len({(x > 0, a * (x - 3) ** 2 > v) for x in xs}) == 4
    lo, hi = 0.05, 5.0
    for _ in range(30):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if four(a) else (lo, a)
    return round(36 * lo, 0)

