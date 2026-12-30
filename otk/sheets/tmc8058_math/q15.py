"""ข้อ 15 — 5 is in the fourth quadrant, so arcsin(sin 5) = 5 − 2π ≈ −1.28, in [−π/2, −π/4).

``check`` searches the angle in [−π/2, π/2] with the same sine; x is the number 5."""
from math import asin, pi, sin

PARAMS = {'x': 5}
ANSWER = 5 - 2 * pi
VARIANTS = [{'x': 7}]


def solve(x=5):
    return x - 2 * pi


def check(x=5):
    lo, hi = -pi / 2, pi / 2
    for _ in range(100):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if sin(t) < sin(x) else (lo, t)
    assert abs(lo - asin(sin(x))) < 1e-9
    return lo
