"""ข้อ 52 — Centre (2, −3), focus (−1, 0): the line 2x − 3y + 2 = 0 is 15/√13 away.

``check`` minimises the distance along the line; n is the numerator of the slope n/3."""
from math import hypot, sqrt

PARAMS = {'n': 2}
ANSWER = 15 / 13 ** 0.5
VARIANTS = [{'n': 4}]


def solve(n=2):
    # nx − 3y + n = 0
    return abs(2 * n + 9 + n) / sqrt(n * n + 9)


def check(n=2):
    # (x + 1)² = −4(y − 1): the focus is one unit below the vertex
    fx, fy = -1, 0
    assert all(abs(hypot(x - fx, y - fy) - (2 - y)) < 1e-9 for x in (-3, 0, 1, 5) for y in [(3 - x * x - 2 * x) / 4])
    lo, hi = -100.0, 100.0
    for _ in range(300):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        da, db = (hypot(t - 2, fy + n / 3 * (t - fx) + 3) for t in (a, b))
        lo, hi = (lo, b) if da < db else (a, hi)
    return hypot(lo - 2, fy + n / 3 * (lo - fx) + 3)
