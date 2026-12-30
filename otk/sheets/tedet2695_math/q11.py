"""ข้อ 11 — Only 1.8; 14/10 is equal to 1 2/5.

``check`` compares in thirtieths; v lists numerator and denominator."""
from fractions import Fraction

PARAMS = {'v': ((9, 10), (4, 3), (12, 10), (14, 10), (18, 10))}
ANSWER = 1
VARIANTS = [{'v': ((9, 10), (4, 3), (15, 10), (14, 10), (18, 10))}]


def solve(v=((9, 10), (4, 3), (12, 10), (14, 10), (18, 10))):
    return sum(Fraction(*x) > Fraction(7, 5) for x in v)


def check(v=((9, 10), (4, 3), (12, 10), (14, 10), (18, 10))):
    return sum(30 * a // b > 42 for a, b in v)

