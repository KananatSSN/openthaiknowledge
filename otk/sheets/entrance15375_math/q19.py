"""ข้อ 19 — det = 4(−1 − tan² θ) = −4 sec² θ = −12, so cos² θ = 1/3 and sin² θ = 2/3.

``check`` halves an interval of θ."""
from fractions import Fraction
from math import pi, sin, tan

PARAMS = {'d': -12}
ANSWER = Fraction(2, 3)
VARIANTS = [{'d': -16}, {'d': -6}]


def solve(d=-12):
    return 1 - Fraction(4, -d)


def check(d=-12):
    def f(t):
        return 2 * -2 - (2 * tan(t)) ** 2
    lo, hi = 0.0, pi / 2 - 1e-9
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) > d else (lo, mid)
    return sin(lo) ** 2
