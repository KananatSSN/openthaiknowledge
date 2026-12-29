"""ข้อ 24 — Q = (1/3, 7/3), so OA runs along (−7, 1): A = 5(−7, 1)/√50.

``check`` turns A round in the second quadrant."""
from math import cos, pi, sin

PARAMS = {'r': (3, 3), 'len': 5}
ANSWER = -4.242640687119285
VARIANTS = [{'r': (5, 2)}, {'len': 10}]


def solve(r=(3, 3), len=5):
    q = -1 + (r[0] + 1) / 3, 2 + (r[1] - 2) / 3
    return len * (q[0] - q[1]) / (q[0] ** 2 + q[1] ** 2) ** 0.5


def check(r=(3, 3), len=5):
    q = (-2 + r[0]) / 3, (4 + r[1]) / 3
    lo, hi = pi / 2, pi
    for _ in range(200):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if q[0] * cos(t) + q[1] * sin(t) > 0 else (lo, t)
    return len * (cos(lo) + sin(lo))
