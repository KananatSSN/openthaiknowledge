"""ข้อ 7 — a²k² + 1 = ak² + a gives k² = 1/a, so g⁻¹(1/k²) = g⁻¹(a) = 1 and f(1) = 2.

``c`` is the 1 of x² + 1. ``check`` takes a = ⅓ and finds k by bisection."""
from fractions import Fraction

PARAMS = {'c': 1}
ANSWER = 2
VARIANTS = [{'c': 2}, {'c': 5}, {'c': Fraction(1, 2)}]


def solve(c):
    return Fraction(1) / (c * c) + c


def check(c):
    a, c = 1 / 3, float(c)
    f, g = (lambda x: x * x + c), (lambda x: a * x)
    lo, hi = 0.0, 100.0
    for _ in range(200):
        k = (lo + hi) / 2
        lo, hi = (k, hi) if f(g(k)) > g(f(k)) else (lo, k)
    return f(1 / lo ** 2 / a)
