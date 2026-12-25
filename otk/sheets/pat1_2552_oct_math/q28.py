"""ข้อ 28 — g(f(3)) = 2·3 = 6, g⁻¹(3) = ⅔ and f(⅔) = 1.5: together 7.5.

``k`` and ``x`` are the 2 and 3. ``check`` finds g⁻¹ by bisection."""
from fractions import Fraction

PARAMS = {'k': 2, 'x': 3}
ANSWER = Fraction(15, 2)
VARIANTS = [{'k': 1}, {'x': 4}, {'k': 5, 'x': 2}]


def solve(k, x):
    return k * x + Fraction(x, k)


def check(k, x):
    f = lambda v: 1 / v
    g = lambda v: k * f(v)
    lo, hi = 1e-6, 100.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if g(m) > x else (lo, m)
    return g(f(x)) + f(lo)
