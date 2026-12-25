"""ข้อ 28 — a = f(⅔) = (−1 + 5/3)/(4/3) = ½.

⅔ is ``x``. ``check`` solves x = a/(1 − a²), the inverse, by bisection."""
import math
from fractions import Fraction

PARAMS = {'x': Fraction(2, 3)}
ANSWER = Fraction(1, 2)
VARIANTS = [{'x': Fraction(3, 8)}, {'x': Fraction(6, 5)}, {'x': Fraction(-2, 3)}]


def solve(x):
    return (-1 + math.sqrt(1 + 4 * x * x)) / (2 * x)


def check(x):
    lo, hi = -1 + 1e-12, 1 - 1e-12                        # x·a² + a − x = 0, from f(x) = a
    for _ in range(200):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if a / (1 - a * a) < x else (lo, a)
    return lo
