"""ข้อ 20 — 3h + 4v = 40 and 2h + v = 20 give h = 8, v = 4, and h + 4v = 24.

``check`` tries the times for the two kinds of sides; t is the 40."""
from fractions import Fraction

PARAMS = {'t': 40}
ANSWER = 24
VARIANTS = [{'t': 35}]


def solve(t=40):
    v = Fraction(2 * t - 60, 5)
    h = (20 - v) / 2
    return h + 4 * v


def check(t=40):
    A, B, C, D = (1, 2), (4, 6), (6, 5), (5, 1)

    def way(p, r, h, v):
        return abs(p[0] - r[0]) * h + abs(p[1] - r[1]) * v
    out = {way(C, D, h / 2, v / 2) for h in range(1, 60) for v in range(1, 60) if way(A, B, h / 2, v / 2) == t and way(B, C, h / 2, v / 2) == 20}
    return out.pop() if len(out) == 1 else None

