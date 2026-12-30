"""ข้อ 16 — PR is a diameter, so PR² = 60² + 25² = 65² and SP² = 65² − 52² = 39².

``check`` puts the points on the circle; rs is the side RS."""
from math import isqrt, asin, sin, pi

PARAMS = {'rs': 52}
ANSWER = 39
TOL = 1e-6
VARIANTS = [{'rs': 25}]


def solve(rs=52):
    return isqrt(60 ** 2 + 25 ** 2 - rs ** 2)


def check(rs=52):
    # half arcs of PQ and QR add up to 90°
    lo, hi = 30.0, 200.0
    for _ in range(200):
        r = (lo + hi) / 2
        lo, hi = (lo, r) if asin(min(1, 30 / r)) + asin(12.5 / r) < pi / 2 else (r, hi)
    r = max(lo, 32.5)
    return round(2 * r * sin(pi / 2 - asin(rs / (2 * r))), 6)

