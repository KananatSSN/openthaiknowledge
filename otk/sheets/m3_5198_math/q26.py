"""ข้อ 26 — r = 6, h = 8 give slant 10, so the lateral area is πrl = 60π = 1320/7 with π = 22/7 (option 4).

The answer is πrl for diameter d and height h. ``check`` integrates the cone's lateral surface numerically."""

from fractions import Fraction

PARAMS = {'d': 12, 'h': 8, 'pi': '22/7'}
ANSWER = 188.57142857142858
VARIANTS = [{'h': 4.5}, {'d': 10, 'h': 12}, {'d': 16, 'h': 6}]
TOL = 1e-6


def solve(d=12, h=8, pi='22/7'):
    import math
    r = Fraction(d, 2)
    lsq = r * r + Fraction(h) ** 2
    return float(Fraction(pi) * r) * math.sqrt(lsq)


def check(d=12, h=8, pi='22/7'):
    import math
    r = d / 2
    p = float(Fraction(pi))
    # lateral area = sum over thin slices of circumference x slant element, with true pi rescaled to the given value
    N = 100000
    tot = 0.0
    for i in range(N):
        z = (i + 0.5) / N * h
        rad = r * (1 - z / h)
        tot += 2 * math.pi * rad * math.hypot(r / h, 1) * (h / N)
    return tot * p / math.pi
