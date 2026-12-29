"""ข้อ 6 — |U + V|² = 25 + 25 + 2U·V = 64.

``check`` turns V round until the sum has the right length."""
from math import atan2, cos, hypot, pi, sin

PARAMS = {'u': (4, 3), 'total': 8}
ANSWER = 7
VARIANTS = [{'total': 6}, {'u': (5, 12), 'total': 10}]


def solve(u=(4, 3), total=8):
    return total ** 2 / 2 - (u[0] ** 2 + u[1] ** 2)


def check(u=(4, 3), total=8):
    r, start = hypot(*u), atan2(u[1], u[0])
    lo, hi = 0.0, pi
    for _ in range(100):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if hypot(u[0] + r * cos(start + t), u[1] + r * sin(start + t)) > total else (lo, t)
    return round(u[0] * r * cos(start + lo) + u[1] * r * sin(start + lo), 9)
