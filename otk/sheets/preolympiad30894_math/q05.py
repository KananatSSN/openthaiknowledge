"""ข้อ 5 — The top is −3(x − y) − 10 = −25, and −25/5 = −5.

x − y = d and the 5 in 3x + 5 is ``c``. ``check`` uses several x."""
from fractions import Fraction

PARAMS = {'d': 5, 'c': 5}
ANSWER = -5
VARIANTS = [{'d': 2}, {'c': 1}, {'d': -4, 'c': 6}]


def solve(d=5, c=5):
    return Fraction(-3 * d - 2 * c, d)


def check(d=5, c=5):
    values = {Fraction(3 * (x + x - d) - 2 * (3 * x + c), d) for x in (0, 3, 11)}
    assert len(values) == 1
    return values.pop()
