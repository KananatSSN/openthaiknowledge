"""ข้อ 19 — the ellipse has centre (−2, 1) and c² = 4 − 2; the line x + y = 0 is 1/√2 away, so AB = 2√(2 − 1/2).

``check`` finds the focus by distances and solves for the two crossings."""
from math import hypot, sqrt

PARAMS = {'k': 2}
ANSWER = 2.449489742783178
VARIANTS = [{'k': -2}, {'k': -6}]


def solve(k=2):
    # (x + 2)² + 2(y − 1)² = 6 − k
    c2 = (6 - k) / 2
    return 2 * sqrt(c2 - 1 / 2)


def check(k=2):
    a, b = sqrt(6 - k), sqrt((6 - k) / 2)
    lo, hi = 0.0, a
    for _ in range(200):
        c = (lo + hi) / 2
        lo, hi = (c, hi) if hypot(c, b) < a else (lo, c)
    # (x + 2)² + (−x − 1)² = c² → 2x² + 6x + 5 − c² = 0
    root = sqrt(36 - 8 * (5 - lo * lo))
    x1, x2 = (-6 - root) / 4, (-6 + root) / 4
    return hypot(x1 - x2, x2 - x1)
