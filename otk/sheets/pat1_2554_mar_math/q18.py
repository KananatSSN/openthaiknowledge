"""ข้อ 18 — for x < 0, √(x³ + x²) = −x√(1 + x), and (1 − √(1 + x))/x → −½.

x³ has the coefficient ``c``. ``check`` takes small negative x."""
import math
from fractions import Fraction

PARAMS = {'c': 1}
ANSWER = Fraction(-1, 2)
TOL = 1e-6
VARIANTS = [{'c': 2}, {'c': 4}, {'c': -3}]


def solve(c):
    return Fraction(-c, 2)


def check(c):
    f = lambda x: (math.sqrt(c * x ** 3 + x * x) + x) / (x * x)
    return 2 * f(-1e-4) - f(-2e-4)
