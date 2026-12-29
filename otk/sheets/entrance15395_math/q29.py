"""ข้อ 29 — 9 + 4 − 12 cos θ = 7 gives cos θ = 1/2, θ = π/3 = π/2 − sin⁻¹(1/2).

``check`` draws two unit vectors at each option's angle."""
from math import acos, asin, cos, hypot, pi, sin, sqrt

PARAMS = {'n': 7}                               # |3u − 2v| = √n
ANSWER = '3'
VARIANTS = [{'n': 19}]
_O = (pi + acos(1 / 2), pi - acos(1 / 2), pi / 2 - asin(1 / 2), pi / 2 - acos(1 / 2))


def solve(n=7):
    t = acos((13 - n) / 12)
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if abs(o - t) < 1e-9)


def check(n=7):
    return ', '.join(str(i) for i, t in enumerate(_O, 1) if 0 <= t <= pi and abs(hypot(3 - 2 * cos(t), 2 * sin(t)) - sqrt(n)) < 1e-9)
