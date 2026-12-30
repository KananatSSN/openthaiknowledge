"""ข้อ 1 — ∠DBC = 45°, so ∠ABD = 15° and ∠ABC = 60°: BC = CD = 5, AC = 5√3 and the area is (5√3 − 5) · 5/2.

``check`` finds ∠DBC by bisection and uses coordinates; h is the length AB."""
from math import cos, pi, sin, sqrt, tan

PARAMS = {'h': 10}
ANSWER = 25 / 2 * (3 ** 0.5 - 1)
VARIANTS = [{'h': 6}]


def solve(h=10):
    return h * h / 8 * (sqrt(3) - 1)


def check(h=10):
    # ∠ADB is the outer angle at D of the right triangle DBC: 90° + ∠DBC
    lo, hi = 0.0, pi / 2
    for _ in range(100):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if pi / 2 + t < 3 * pi / 4 else (lo, t)
    whole = lo + lo / 3
    A, D = (0, h * sin(whole)), (0, h * cos(whole) * tan(lo))
    return abs(A[1] - D[1]) * h * cos(whole) / 2
