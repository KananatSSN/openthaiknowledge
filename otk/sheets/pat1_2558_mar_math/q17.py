"""ข้อ 17 — near 0 the top is 10x, and x/(√(x + a) − √a) → 2√a, so 20√a = 80, a = 16 and 256 + 16 + 58 = 330.

5 is ``k``, 80 is ``L`` and 58 is ``c``. ``check`` finds a by bisection on the quotient near 0."""
import math
from fractions import Fraction

PARAMS = {'k': 5, 'L': 80, 'c': 58}
ANSWER = 330
TOL = 1e-4
VARIANTS = [{'L': 40}, {'k': 2, 'L': 24}, {'k': 4, 'L': 48, 'c': 0}]


def solve(k, L, c):
    a = Fraction(L, 4 * k) ** 2
    return a * a + a + c


def check(k, L, c):
    def limit(a, h=1e-3):
        g = lambda x: (abs(k * x + 1) - abs(k * x - 1)) / (math.sqrt(x + a) - math.sqrt(a))
        return (g(h) + g(-h)) / 2
    lo, hi = 0.1, 1000.0
    for _ in range(80):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if limit(a) < L else (lo, a)
    return lo * lo + lo + c
