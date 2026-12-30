"""ข้อ 39 — a = 17,500, c = 10,500, b = 14,000: the half chord is b²/a = 11,200, so 7,200 miles above the surface.

``check`` finds the point above the focus from the constant focal sum; far is the greatest height."""
from math import hypot

PARAMS = {'far': 24000}
ANSWER = 7200
VARIANTS = [{'far': 38000}]


def solve(far=24000):
    # the half chord is the harmonic mean of the two extreme distances from the focus
    p, q = 7000, far + 4000
    return 2 * p * q / (p + q) - 4000


def check(far=24000):
    total = 3000 + 4000 + 4000 + far
    gap = total - 2 * 7000           # distance between the foci
    lo, hi = 0.0, float(total)
    for _ in range(100):
        h = (lo + hi) / 2
        lo, hi = (h, hi) if h + hypot(h, gap) < total else (lo, h)
    return round(lo - 4000, 6)
