"""ข้อ 74 — Adding the equations: 2x = 36/13, so x = 18/13.

px + ry = c and sx − ry = c with r = 3/2. ``check`` uses Cramer's rule."""
from fractions import Fraction

PARAMS = {'p': Fraction(5, 4), 's': Fraction(3, 4), 'c': Fraction(18, 13)}
ANSWER = Fraction(18, 13)
VARIANTS = [{'p': Fraction(9, 4)}, {'c': Fraction(5)}, {'s': Fraction(1, 4), 'c': Fraction(3, 7)}]


def solve(p=Fraction(5, 4), s=Fraction(3, 4), c=Fraction(18, 13)):
    return 2 * c / (p + s)


def check(p=Fraction(5, 4), s=Fraction(3, 4), c=Fraction(18, 13)):
    r = Fraction(3, 2)
    return (c * -r - r * c) / (p * -r - r * s)
