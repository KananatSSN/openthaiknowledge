"""ข้อ 10 — A = (t, t²/4) and B = (−t, t²/4) with a 60° apex need t²/4 = √3 t, so t = 4√3, the side is 8√3 and the area 48√3.

The answer is the coefficient of √3. The parabola is y = x²/(4c) with c = 1. ``check`` finds t by bisection."""

from fractions import Fraction

PARAMS = {'c': 1}
ANSWER = 48
VARIANTS = [{'c': 2}, {'c': 3}, {'c': 0.5}]
TOL = 1e-6


def solve(c=1):
    # t = 4√3 c, and the area (√3/4)(2t)^2 = √3 t^2 = √3 · 48c^2
    v = 48 * Fraction(c).limit_denominator(1000) ** 2
    return int(v) if v.denominator == 1 else float(v)


def check(c=1):
    import math
    f = lambda t: (t * t / (4 * c)) / t - math.tan(math.radians(60))
    lo, hi = 1e-9, 1e6
    for _ in range(300):
        m = (lo + hi) / 2
        if f(m) < 0:
            lo = m
        else:
            hi = m
    area = math.sqrt(3) / 4 * (2 * lo) ** 2
    v = area / math.sqrt(3)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
