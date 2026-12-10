"""ข้อ 13 — 345 = 271 + 74, so 345³ − 271³ − 74³ = 3·345·271·74, and divided by 23·30·271 that is 111.

The answer is the value. ``check`` computes the integers directly."""

from fractions import Fraction

PARAMS = {'b': 271, 'c': 74, 'den': (23, 30, 271)}
ANSWER = 111
VARIANTS = [{'c': 92}, {'b': 230, 'c': 115, 'den': (23, 30, 115)}, {'c': 46}]


def solve(b=271, c=74, den=(23, 30, 271)):
    a = b + c
    v = Fraction(3 * a * b * c, den[0] * den[1] * den[2])
    return int(v) if v.denominator == 1 else float(v)


def check(b=271, c=74, den=(23, 30, 271)):
    a = b + c
    v = Fraction(a ** 3 - b ** 3 - c ** 3, den[0] * den[1] * den[2])
    return int(v) if v.denominator == 1 else float(v)
