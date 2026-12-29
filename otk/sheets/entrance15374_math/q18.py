"""ข้อ 18 — cot 2x + cosec 2x = cot x, so 4 sin x cos x = cos x/sin x: sin² x = 1/4, x = π/6 and sin² 4x + cos² x = 3/4 + 3/4.

``check`` halves an interval of x on the equation as printed."""
from math import asin, cos, pi, sin, sqrt

PARAMS = {'k': 2}
ANSWER = 1.5
VARIANTS = [{'k': 1}, {'k': 3}]


def solve(k=2):
    x = asin(sqrt(1 / (2 * k)))         # k sin 2x = cot x gives 2k sin² x = 1
    return sin(4 * x) ** 2 + cos(x) ** 2


def check(k=2):
    def f(x):
        return k * sin(2 * x) - cos(2 * x) / sin(2 * x) - 1 / sin(2 * x)
    lo, hi = 1e-6, pi / 2 - 1e-3        # negative near 0, positive near π/2
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) < 0 else (lo, mid)
    return sin(4 * lo) ** 2 + cos(lo) ** 2
