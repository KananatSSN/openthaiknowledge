"""ข้อ 1 — (1/x + 1/y)/(1/x − 1/y) = (x + y)/(y − x) = −20/21.

``check`` uses numbers x and y; r is the 20/21."""
from fractions import Fraction

PARAMS = {'r': Fraction(20, 21)}
ANSWER = Fraction(-20, 21)
VARIANTS = [{'r': Fraction(3, 5)}]


def solve(r=Fraction(20, 21)):
    return -r


def check(r=Fraction(20, 21)):
    # x + y = 2p and x − y = 2q
    x, y = Fraction(r.numerator + r.denominator), Fraction(r.numerator - r.denominator)
    assert (x + y) / (x - y) == r
    return (1 / x + 1 / y) / (1 / x - 1 / y)

