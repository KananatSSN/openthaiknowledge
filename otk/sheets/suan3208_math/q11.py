"""ข้อ 11 — x = 2, so 2y/5 = 2 and y = 5: 7y − 11 = 24.

The answer is 7y − 11. ``check`` tries values."""

from fractions import Fraction

PARAMS = {'a': 4, 'b': 3, 'c': 11}
ANSWER = 24
VARIANTS = [{'c': 19}, {'a': 2, 'c': 7}, {'b': -1, 'c': 7}]


def solve(a=4, b=3, c=11):
    x = Fraction(c - b, a)
    y = (7 * x - 6) / 4 * Fraction(5, 2)
    v = 7 * y - 11
    return int(v) if v.denominator == 1 else float(v)


def check(a=4, b=3, c=11):
    x = next(Fraction(i, 100) for i in range(-10 ** 4, 10 ** 4) if a * Fraction(i, 100) + b == c)
    y = next(Fraction(j, 100) for j in range(-10 ** 5, 10 ** 5) if 2 * Fraction(j, 100) / 5 == (7 * x - 6) / 4)
    v = 7 * y - 11
    return int(v) if v.denominator == 1 else float(v)
