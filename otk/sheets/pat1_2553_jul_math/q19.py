"""ข้อ 19 — for x < 1, |x³ − 1|/(x − 1) = −(x² + x + 1) → −3. a + b = −3 and 5a + b = 5 give a = 2, b = −5: −10.

The value from x = 5 on is ``v``. ``check`` takes the left limit numerically."""
from fractions import Fraction

PARAMS = {'v': 5}
ANSWER = -10
TOL = 1e-6
VARIANTS = [{'v': 1}, {'v': -3}, {'v': 9}]


def solve(v):
    a = Fraction(v + 3, 4)
    return a * (-3 - a)


def check(v):
    g = lambda x: abs(x ** 3 - 1) / (x - 1)
    left = 2 * g(1 - 1e-5) - g(1 - 2e-5)
    slope = (v - left) / (5 - 1)
    return slope * (left - slope)
