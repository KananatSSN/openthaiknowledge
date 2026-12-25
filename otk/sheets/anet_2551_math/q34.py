"""ข้อ 34 — b = 1 and 2a = 4, so f(−1/∛2) = ½ and f(½) = 2·¼ + 1 = 1.5.

4 is ``d``. ``check`` finds a from difference quotients."""
from fractions import Fraction

PARAMS = {'d': 4}
ANSWER = Fraction(3, 2)
VARIANTS = [{'d': 1}, {'d': -8}, {'d': 10}]


def solve(d):
    return Fraction(d, 8) + 1


def check(d):
    b = (-1e-12) ** 3 + 1                                 # the value next to 0 on the left
    slope = lambda a: ((a * 1.5 ** 2 + b) - (a * 0.5 ** 2 + b)) / 1.0
    a = d / slope(1)
    f = lambda x: a * x * x + b if x >= 0 else x ** 3 + 1
    return f(f(-(2 ** (-1 / 3))))
