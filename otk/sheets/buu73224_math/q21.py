"""ข้อ 21 — f = e^{x^p + y^q} (p = 7, q = 5): f_x = p x^{p−1} f, f_xy = p q x^{p−1}y^{q−1} f = 35x⁶y⁴e^{x⁷ + y⁵}.

The answer is f_xy at (0.8, 0.9) and (1.0, 0.5). ``check`` differences in x, then in y (buu73217 ``_num.deriv``).
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"p": 7, "q": 5}
POINTS = ((0.8, 0.9), (1.0, 0.5))
VARIANTS = [{"p": 2}, {"q": 3}, {"p": 3, "q": 2}]
TOL = 1e-5


def solve(p=7, q=5):
    return tuple(p * q * x ** (p - 1) * y ** (q - 1) * math.exp(x ** p + y ** q) for x, y in POINTS)


def check(p=7, q=5):
    def f(x, y):
        return math.exp(x ** p + y ** q)

    return tuple(deriv(lambda s: deriv(lambda r: f(r, s), x, 1e-3), y, 1e-3) for x, y in POINTS)


ANSWER = solve()
