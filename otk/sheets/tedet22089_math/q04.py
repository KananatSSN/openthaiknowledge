"""ข้อ 4 — Only b and c.

``check`` compares twice the dividend with the divisor; o lists whole part, numerator, denominator and divisor."""
from fractions import Fraction

PARAMS = {'o': ((3, 1, 3, 8), (4, 1, 6, 5), (5, 1, 5, 4), (2, 1, 10, 9), (4, 4, 5, 10))}
ANSWER = 2
VARIANTS = [{'o': ((3, 1, 3, 6), (4, 1, 6, 5), (5, 1, 5, 4), (2, 1, 10, 9), (4, 4, 5, 10))}]


def solve(o=((3, 1, 3, 8), (4, 1, 6, 5), (5, 1, 5, 4), (2, 1, 10, 9), (4, 4, 5, 10))):
    return sum((w + Fraction(a, b)) / d > Fraction(1, 2) for w, a, b, d in o)


def check(o=((3, 1, 3, 8), (4, 1, 6, 5), (5, 1, 5, 4), (2, 1, 10, 9), (4, 4, 5, 10))):
    return len([d for w, a, b, d in o if 2 * (w * b + a) > d * b])

