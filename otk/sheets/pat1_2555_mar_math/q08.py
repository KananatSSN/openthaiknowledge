"""ข้อ 8 — F = (3, −2), radius 3, and the circle touches the y-axis at V = (0, −2). p = 3, AB = 4p = 12 and the area is 18.

The circle is x² + y² − 2hx + 4y + 4 = 0 with ``h`` = 3. ``check`` finds the half-chord from the focus–directrix rule."""
import math

PARAMS = {'h': 3}
ANSWER = 18
VARIANTS = [{'h': 1}, {'h': 5}, {'h': -2}]


def solve(h):
    return 2 * h * h


def check(h):
    F, r = (h, -2), math.sqrt(h * h + 4 - 4)
    V = (0, -2)
    assert abs(math.dist(F, V) - r) < 1e-12
    directrix = -h
    lo, hi = 0.0, 100.0
    for _ in range(100):                                  # the point (h, −2 + t) of the parabola
        t = (lo + hi) / 2
        lo, hi = (t, hi) if t < abs(h - directrix) else (lo, t)
    return round(t * math.dist(F, V), 9)
