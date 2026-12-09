"""ข้อ 23 — a quarter of a circle of radius 32 rolls into a cone of slant 32 whose base circumference is 16π, so r = 8 and
h = √(32² − 8²) = 8√15.

The answer is h. ``solve`` uses the arc length; ``check`` bisects h against the slant height."""

PARAMS = {'R': 32, 'parts': 4}
ANSWER = 8 * 15 ** 0.5
VARIANTS = [{'parts': 2}, {'R': 20}, {'R': 36, 'parts': 3}]
TOL = 1e-9


def solve(R=32, parts=4):
    r = R / parts
    return (R * R - r * r) ** 0.5


def check(R=32, parts=4):
    import math
    r = 2 * math.pi * R / parts / (2 * math.pi)
    lo, hi = 0.0, float(R)
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if math.hypot(r, m) < R else (lo, m)
    return lo
