"""ข้อ 19 — The points give a = −5, b = 0, c = 5, so ข, ค and ง are all wrong conclusions.

Defective item: with y = −10x² + 5x + 5, options ก, ข and ค would be right, so ง is the intended one,
but that curve misses (−2, −15). The answer lists every wrong conclusion; ``c`` is the Y intercept.
``check`` tests the options on the fitted curve."""
from fractions import Fraction

PARAMS = {'c': 5}
ANSWER = 'ข, ค, ง'
VARIANTS = [{'c': 1}, {'c': 9}, {'c': 3}]


def solve(c=5):
    # a + b = −c and 4a − 2b = −15 − c
    a = Fraction(-15 - 3 * c, 6)
    b = -c - a
    truth = {'ก': a < 0, 'ข': a * a + b * b + c * c == 150, 'ค': -b / (2 * a) == Fraction(1, 4),
             'ง': b * b == 4 * a * c}
    return ', '.join(k for k, t in truth.items() if not t)


def check(c=5):
    def y(x):                                    # Lagrange through (0, c), (1, 0), (−2, −15)
        return Fraction(c * (x - 1) * (x + 2), -2) + Fraction(-15 * x * (x - 1), 6)

    a = (y(1) + y(-1)) / 2 - y(0)
    b = (y(1) - y(-1)) / 2
    h = Fraction(1, 4)
    zeros = 1 if a + b + c == 0 and a == c else 2
    truth = {'ก': y(50) < 0 and y(-50) < 0, 'ข': a ** 2 + b ** 2 + y(0) ** 2 == 150,
             'ค': y(h - 1) == y(h + 1), 'ง': zeros == 1}
    return ', '.join(k for k, t in truth.items() if not t)
