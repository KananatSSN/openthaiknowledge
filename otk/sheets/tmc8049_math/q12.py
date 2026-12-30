"""ข้อ 12 — ∠DBC = 30° and ∠ABC = 45°: BC = 5√2, CD = 5√2/√3 and the area is 25(1 − 1/√3) = (25√3/3)(√3 − 1).

``check`` finds ∠DBC by bisection and uses coordinates; h is AB."""
from math import cos, pi, sin, sqrt, tan

PARAMS = {'h': 10}
ANSWER = 25 * 3 ** 0.5 / 3 * (3 ** 0.5 - 1)
VARIANTS = [{'h': 6}]


def solve(h=10):
    return h * h / 4 * (1 - 1 / sqrt(3))


def check(h=10):
    lo, hi = 0.0, pi / 2
    for _ in range(100):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if pi / 2 + t < 2 * pi / 3 else (lo, t)
    whole = lo + lo / 2
    return (h * sin(whole) - h * cos(whole) * tan(lo)) * h * cos(whole) / 2
