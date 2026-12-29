"""ข้อ 2 — −3/4 − (√3/2) cos θ = −3/2 gives cos θ = √3/2, so sec² θ + 2 tan² θ = 4/3 + 2/3.

``check`` halves an interval of θ on the equation as printed."""
from math import cos, pi, sin, tan

PARAMS = {'right': -1.5}
ANSWER = 2
VARIANTS = [{'right': -1.2}, {'right': -1}]


def solve(right=-1.5):
    c2 = (4 / 3) * (right + 0.75) ** 2
    return 3 / c2 - 2


def check(right=-1.5):
    def f(t):
        return sin(pi / 3) * cos(5 * pi / 6) + sin(4 * pi / 3) * cos(t)
    lo, hi = 0.0, pi / 2                # f rises with t
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) < right else (lo, mid)
    return 1 / cos(lo) ** 2 + 2 * tan(lo) ** 2
