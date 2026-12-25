"""ข้อ 18 — f′(x) = 2x^(−1/3), f′(8) = 1, so (f ∘ g)′(1) = 1·⅔ = ⅔.

``g`` and ``dg`` are g(1) and g′(1). ``check`` takes the derivative numerically."""
from fractions import Fraction

PARAMS = {'g': 8, 'dg': Fraction(2, 3)}
ANSWER = Fraction(2, 3)
TOL = 1e-6
VARIANTS = [{'g': 1}, {'g': 27, 'dg': 6}, {'dg': -1}]


def solve(g, dg):
    return 2 * dg / round(g ** (1 / 3), 12)


def check(g, dg):
    h = 1e-5
    f = lambda x: 3 * (g + float(dg) * (x - 1)) ** (2 / 3)
    return (f(1 + h) - f(1 - h)) / (2 * h)
