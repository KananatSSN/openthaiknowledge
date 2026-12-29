"""ข้อ 3 — the two distances differ by 2a = 6; 3 − 6 is negative, so the other distance is 9.

``check`` walks along the branch near one focus to the point at the given distance."""
from math import hypot, sqrt

PARAMS = {'a2': 9, 'b2': 16, 'd': 3}
ANSWER = 9
VARIANTS = [{'d': 4}, {'a2': 16, 'b2': 9, 'd': 2}]


def solve(a2=9, b2=16, d=3):
    return d + 2 * sqrt(a2)


def check(a2=9, b2=16, d=3):
    c = sqrt(a2 + b2)

    def point(y):
        return sqrt(a2 * (1 + y * y / b2)), y
    lo, hi = 0.0, 100.0
    for _ in range(100):
        mid = (lo + hi) / 2
        x, y = point(mid)
        lo, hi = (mid, hi) if hypot(x - c, y) < d else (lo, mid)
    x, y = point(lo)
    return hypot(x + c, y)
