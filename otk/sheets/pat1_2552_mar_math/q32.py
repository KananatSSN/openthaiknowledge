"""ข้อ 32 — A = 4/3 and B = 2·c³/12 = c³/6, so c³ = 8 and c = 2.

The 4 of x²/4 is ``k``. ``check`` uses Simpson's rule and bisection."""
from fractions import Fraction

PARAMS = {'k': 4}
ANSWER = 2
VARIANTS = [{'k': 32}, {'k': Fraction(1, 2)}, {'k': 108}]


def solve(k):
    return float(2 * k) ** (1 / 3)


def check(k):
    simpson = lambda f, a, b: (b - a) / 6 * (f(a) + 4 * f((a + b) / 2) + f(b))
    A = simpson(lambda x: 1 - x * x, -1, 1)
    lo, hi = 0.0, 50.0
    for _ in range(200):
        c = (lo + hi) / 2
        lo, hi = (c, hi) if simpson(lambda x: x * x / float(k), -c, c) < A else (lo, c)
    return lo
