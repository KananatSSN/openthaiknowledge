"""ข้อ 23 — sin θ = −12/13 and cos θ = −5/13: sec θ − csc θ = −13/5 + 13/12 = −91/60.

``check`` takes the angle from the tangent."""
from math import atan2, cos, sin

PARAMS = {'third': True}                        # π < θ < 3π/2, or 0 < θ < π/2
ANSWER = '3'
VARIANTS = [{'third': False}]


def _list(s, c):
    t = (s - c - 7 / 13, c / s - 1 / s + 2 / 3, 1 / c - 1 / s + 91 / 60, 1 / c - c - 144 / 65)
    return ', '.join(str(i) for i, v in enumerate(t, 1) if abs(v) < 1e-9)


def solve(third=True):
    k = -1 if third else 1
    return _list(k * 12 / 13, k * 5 / 13)


def check(third=True):
    t = atan2(-12, -5) if third else atan2(12, 5)
    return _list(sin(t), cos(t))
