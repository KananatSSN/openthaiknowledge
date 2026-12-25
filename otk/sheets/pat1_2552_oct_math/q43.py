"""ข้อ 43 — 2(2a + b/2) = a + b gives a = 0, so f = b√x and f(4)/f′(9) = 2b/(b/6) = 12.

2 is ``k``. ``check`` takes b = 2, finds a, and differentiates numerically."""
import math
from fractions import Fraction

PARAMS = {'k': 2}
ANSWER = 12
TOL = 1e-6
VARIANTS = [{'k': 1}, {'k': 3}, {'k': 4}]


def solve(k):
    b = 1
    a = Fraction(2 - k, 2 * (2 * k - 1))
    return (16 * a + 2 * b) / (18 * a + Fraction(b, 6))


def check(k):
    h = 1e-3
    f = lambda a, x: a * x * x + 2 * math.sqrt(x)
    slope = lambda a, x: (8 * (f(a, x + h) - f(a, x - h)) - (f(a, x + 2 * h) - f(a, x - 2 * h))) / (12 * h)
    gap = lambda a: k * slope(a, 1) - f(a, 1)
    a = -gap(0) / (gap(1) - gap(0))
    return f(a, 4) / slope(a, 9)
