"""ข้อ 59 — x = 3, y = −4, so x − y = 7.

3x + y = p, x − 2y = q. ``check`` searches the integers."""
from fractions import Fraction

PARAMS = {'p': 5, 'q': 11}
ANSWER = 7
VARIANTS = [{'q': 4}, {'p': 10, 'q': 1}, {'p': -2, 'q': 18}]


def solve(p=5, q=11):
    x = Fraction(2 * p + q, 7)
    return x - (p - 3 * x)


def check(p=5, q=11):
    return next(x - (p - 3 * x) for x in range(-100, 101) if x - 2 * (p - 3 * x) == q)
