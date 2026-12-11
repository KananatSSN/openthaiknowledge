"""ข้อ 9 — L₁ has slope 4/3; y′ = 2x − 8/3 = 4/3 at x = 2, y = 1, so L₂ is 4x − 3y − 5 = 0. The lines are
|10 − (−5)|/5 = 3 apart.

L₁: Ax + By + C = 0; curve y = x² + bx + c. ``check`` finds the tangent point by bisecting a numerical derivative and
measures that point's distance to L₁."""
import math
from fractions import Fraction

PARAMS = {'A': 4, 'B': -3, 'C': 10, 'b': Fraction(-8, 3), 'c': Fraction(7, 3)}
ANSWER = 3
TOL = 1e-6
VARIANTS = [{'A': 2, 'B': -1, 'C': 0, 'b': 0, 'c': 0}, {'A': 1, 'B': 1, 'C': 3, 'b': 1, 'c': 0},
            {'A': 6, 'B': -2, 'C': 1, 'b': -1, 'c': 5}]


def solve(A=4, B=-3, C=10, b=Fraction(-8, 3), c=Fraction(7, 3)):
    m = Fraction(-A, B)
    x0 = (m - b) / 2
    y0 = x0 * x0 + b * x0 + c
    C2 = -(A * x0 + B * y0)
    return abs(C - C2) / math.sqrt(A * A + B * B)


def check(A=4, B=-3, C=10, b=Fraction(-8, 3), c=Fraction(7, 3)):
    f = lambda x: x * x + float(b) * x + float(c)
    m = -A / B
    d = lambda x: (f(x + 1e-6) - f(x - 1e-6)) / 2e-6 - m
    lo, hi = -1000.0, 1000.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if d(mid) < 0 else (lo, mid)
    x0 = (lo + hi) / 2
    return abs(A * x0 + B * f(x0) + C) / math.hypot(A, B)
