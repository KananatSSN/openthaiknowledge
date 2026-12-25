"""ข้อ 37 — the first limit is f′(2) = 12a + 4b = 0, and ∫₀¹ f = a/4 + b/3 + 1 = 1/4, so a = 1, b = −3.
The last limit is f″(4) = 24a + 2b = 18.

f′ vanishes at ``r``, the integral is ``area`` and f″ is taken at ``at``. ``check`` fits a from two trial values with
Simpson's rule and takes f″ as a second difference, exact for a cubic."""
from fractions import Fraction

PARAMS = {'r': 2, 'area': Fraction(1, 4), 'at': 4}
ANSWER = 18
VARIANTS = [{'at': 1}, {'r': 4}, {'r': 3, 'area': 2, 'at': 5}]


def solve(r, area, at):
    a = (area - 1) / (Fraction(1, 4) - Fraction(r, 2))   # b = −3ar/2
    return 6 * a * at - 3 * a * r


def check(r, area, at):
    def cubic(a):
        b = Fraction(-3 * r, 2) * a
        return lambda x: a * x ** 3 + b * x ** 2 + 1
    integral = lambda f: (f(0) + 4 * f(Fraction(1, 2)) + f(1)) / 6
    i0, i1 = integral(cubic(Fraction(0))), integral(cubic(Fraction(1)))
    f = cubic((area - i0) / (i1 - i0))
    assert f(r + 1) - f(r) != f(r) - f(r - 1) or r == 0
    return f(at + 1) - 2 * f(at) + f(at - 1)
