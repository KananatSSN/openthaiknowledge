"""ข้อ 18 — completing squares: (y − 3)²/3 − (x − 1)²/2 = 1, so c² = 5; A is level with the centre and 3 from both foci.

``check`` reads the foci off the vertices and asymptotes, then slides A along y = 3."""
from math import hypot, sqrt

PARAMS = {'k': 9, 'r': 3}
ANSWER = 4.242640687119285
VARIANTS = [{'r': 5}, {'k': 3, 'r': 6}]


def solve(k=9, r=3):
    m = 15 - k                          # 2(y − 3)² − 3(x − 1)² = 15 − k
    c2 = m / 2 + m / 3
    return hypot(1 + sqrt(r * r - c2), 3)


def check(k=9, r=3):
    # the two y's of the curve on its axis x = 1, and the slope of its asymptotes
    root = sqrt(144 - 8 * (k + 3))
    a = root / 4
    b = a / sqrt(3 / 2)
    foci = [(1, 3 + s * hypot(a, b)) for s in (1, -1)]
    lo, hi = 1.0, 1.0 + r
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if max(hypot(mid - x, 3 - y) for x, y in foci) < r else (lo, mid)
    return hypot(lo, 3)
