"""ข้อ 37 — x³ − 3x − 2 = (x − 2)(x + 1)², so f(2) = 9 = a − b = 5 + 2a: a = 2, b = −7 and a² + b² = 53.

The 1 in x² + ax + 1 is ``c``. ``check`` finds the left limit numerically."""
from fractions import Fraction

PARAMS = {'c': 1}
ANSWER = 53
VARIANTS = [{'c': 5}, {'c': -1}, {'c': 2}]


def solve(c):
    a = Fraction(5 - c, 2)
    return a * a + (a - 9) ** 2


def check(c):
    left = lambda h: (Fraction(2 - h) ** 3 - 3 * (2 - h) - 2) / -h
    h = Fraction(1, 10 ** 6)
    limit = round(2 * left(h) - left(2 * h), 6)
    a = next(Fraction(k, 2) for k in range(-100, 100) if 4 + k + c == limit)
    b = a - limit
    return a * a + b * b
