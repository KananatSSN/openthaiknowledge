"""ข้อ 9 — The left side is −2cos x/(2 + cos x) = 2/3, so cos x = −1/2: x = 2π/3, 4π/3, 8π/3 with sum 14π/3.

``check`` adds up the series and scans for sign changes; top is the end of the range in units of π."""
from fractions import Fraction
from math import asin, cos, pi

PARAMS = {'top': 3}
ANSWER = '14π/3'
VARIANTS = [{'top': 5}]


def solve(top=3):
    xs = [Fraction(k, 3) for k in range(3 * top) if k % 6 in (2, 4)]
    return show(sum(xs))


def show(s):
    return f'{s.numerator}π' + (f'/{s.denominator}' if s.denominator > 1 else '')


def check(top=3):
    def gap(x):
        c = cos(x)
        u = sum(c * (-c / 2) ** k for k in range(60))
        # cos x = 1 gives u = 2/3 at most, cos x = −1 gives −2; arcsin needs |u| ≤ 1
        return None if abs(u) > 1 else cos(pi / 2 + asin(u)) - 2 / 3
    total, step = 0, 0.01
    for k in range(int(top * pi / step)):
        lo, hi = k * step, (k + 1) * step
        a, b = gap(lo), gap(hi)
        if a is not None and b is not None and a * b < 0:
            for _ in range(60):
                x = (lo + hi) / 2
                lo, hi = (x, hi) if gap(x) * a > 0 else (lo, x)
            total += lo
    return show(Fraction(total / pi).limit_denominator(100))
