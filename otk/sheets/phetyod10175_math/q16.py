"""ข้อ 16 — (3 cos θ + 2)(2 cos θ − 1) = 0 gives θ = 60°, AC = 10, BC = 5√3: 15 + 5√3.

``check`` bisects the equation for θ."""
from math import cos, pi, sqrt, tan

PARAMS = {'ab': 5}
ANSWER = 15 + 5 * 3 ** 0.5
VARIANTS = [{'ab': 8}]


def solve(ab=5):
    return ab * (1 + 2 + sqrt(3))


def check(ab=5):
    lo, hi = 0.0, pi / 2
    for _ in range(100):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if 6 * cos(t) ** 2 + cos(t) - 2 > 0 else (lo, t)
    return ab + ab / cos(lo) + ab * tan(lo)
