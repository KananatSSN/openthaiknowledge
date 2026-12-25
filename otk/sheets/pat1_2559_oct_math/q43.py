"""ข้อ 43 — 2a + b = 3(a + b) and a + b = 6 give a = 12, b = −6; f = 4x³ − 3x² + c with 15 − 7 + c = 18, c = 10; f(2) = 30.

``slope`` is f′(1), ``m`` the 3 and ``area`` the integral. ``check`` searches a in halves and fixes c by Simpson's rule."""
from fractions import Fraction

PARAMS = {'slope': 6, 'm': 3, 'area': 18}
ANSWER = 30
VARIANTS = [{'slope': 4}, {'m': 4, 'area': 10}, {'m': 1, 'slope': 2, 'area': 5}]


def solve(slope, m, area):
    a = (m - 1) * slope                                  # f″(1) = 2a + b = a + slope
    b = slope - a
    F = lambda x: Fraction(a * x ** 4, 12) + Fraction(b * x ** 3, 6)
    c = area - (F(2) - F(1))
    return Fraction(8 * a, 3) + 2 * b + c


def check(slope, m, area):
    found = []
    for i in range(-80, 81):
        a = Fraction(i, 2)
        b = slope - a
        d1 = lambda x: a * x * x + b * x
        if (d1(2) - d1(0)) / 2 == m * d1(1):             # exact for a quadratic: f″(1)
            f = lambda x: a * x ** 3 / 3 + b * x * x / 2
            c = area - (f(1) + 4 * f(Fraction(3, 2)) + f(2)) / 6
            found.append(f(2) + c)
    return found[0] if len(found) == 1 else None
