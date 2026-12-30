"""ข้อ 21 — XY is perpendicular to CM = 18 and halves it: 20 · 9/2 = 90.

``check`` uses coordinates; c is the 36."""
from fractions import Fraction
from math import cos, hypot, pi, sin

PARAMS = {'c': 36}
ANSWER = 90
TOL = 1e-06
VARIANTS = [{'c': 30}]


def solve(c=36):
    return Fraction(20 * c, 8)


def check(c=36):
    # M = (c/2)(cos t, sin t); the crease meets the legs at h/cos t and h/sin t with h = c/4
    h = c / 4
    lo, hi = 1e-6, pi / 4
    for _ in range(200):
        t = (lo + hi) / 2
        if hypot(h / cos(t), h / sin(t)) > 20:
            lo = t
        else:
            hi = t
    return round(h / cos(t) * h / sin(t) / 2, 6) if abs(hypot(h / cos(t), h / sin(t)) - 20) < 1e-6 else None

