"""ข้อ 17 — g(x) = (a − 2x − ax²)/(x² + 1). At 2: (2a + 1)/5 = (−3a − 4)/5, a = −1. h(−2) = g(−2) = (−1 + 4 + 4)/5 = 7/5 and
h(2) = −1/5: 14/5 + 1/5 = 3.

The 1 in ax + 1 is ``c``. ``check`` takes the derivative numerically."""
from fractions import Fraction

PARAMS = {'c': 1}
ANSWER = 3
TOL = 1e-5
VARIANTS = [{'c': 5}, {'c': -2}, {'c': 10}]


def solve(c):
    a = Fraction(-c)                                      # 2a + c = −3a − 4c
    g = lambda x: (a - 2 * c * x - a * x * x) / (x * x + 1)
    return 2 * g(-2) - (2 * a + c) / 5


def check(c):
    f = lambda a, x: (a * x + c) / (x * x + 1)
    g = lambda a, x: (x * x + 1) * (f(a, x + 1e-5) - f(a, x - 1e-5)) / 2e-5
    gap = lambda a: f(a, 2) - g(a, 2)                     # linear in a
    a = gap(0) / (gap(0) - gap(1))
    return 2 * g(a, -2) - f(a, 2)
