"""ข้อ 4 — |A·B|² + |A × B|² = |A|²|B|² = 9 + 0.16 + t² = 14, so |t| = √4.84.

``check`` bisects t with a unit vector of its own."""
from math import sqrt

PARAMS = {'s': 14}
ANSWER = 2.2
VARIANTS = [{'s': 10}]


def solve(s=14):
    return sqrt(s - 9 - 0.16)


def check(s=14):
    a = (2 / 7, 3 / 7, 6 / 7)

    def total(t):
        b = (3, -0.4, t)
        dot = sum(x * y for x, y in zip(a, b))
        cross = (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
        return dot ** 2 + sum(x * x for x in cross)
    lo, hi = 0.0, 100.0
    for _ in range(100):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if total(t) < s else (lo, t)
    return lo
