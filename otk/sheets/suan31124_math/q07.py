"""ข้อ 7 — the bottom is 1 − 25/97 = 72/97 and the top 18/25, so the quotient is 97/100 and 1 − 0.97 = 0.03.

The answer is the value. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'c': (2, 3)}
ANSWER = 0.03
VARIANTS = [{'c': (1, 3)}, {'c': (1, 2)}, {'c': (3, 4)}]
TOL = 1e-9


def solve(c=(2, 3)):
    v = 1 - (Fraction(3, 5) * Fraction(6, 5)) / (1 - 1 / (4 - 1 / (9 - Fraction(*c))))
    return float(round(v, 2))


def check(c=(2, 3)):
    v = 1 - (0.6 * 1.2) / (1 - 1 / (4 - 1 / (9 - c[0] / c[1])))
    return round(v, 2)
