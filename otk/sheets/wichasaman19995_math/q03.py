"""ข้อ 3 — the foot of the perpendicular from the origin to 2x − y + 5 = 0 is (−2, 1).

The answer is the point (x, y). ``check`` minimises the squared distance along the line's direction."""

from fractions import Fraction

PARAMS = {'a': 2, 'b': -1, 'c': 5}
ANSWER = (Fraction(-2), Fraction(1))
VARIANTS = [{'c': -10}, {'a': 3, 'b': 4}, {'a': 1, 'b': 1, 'c': 2}]


def solve(a=2, b=-1, c=5):
    d = a * a + b * b
    return (Fraction(-a * c, d), Fraction(-b * c, d))


def check(a=2, b=-1, c=5):
    p0 = (Fraction(-c, a), Fraction(0)) if a else (Fraction(0), Fraction(-c, b))
    d = (Fraction(-b), Fraction(a))                       # along the line
    t = -(p0[0] * d[0] + p0[1] * d[1]) / (d[0] ** 2 + d[1] ** 2)
    return (p0[0] + t * d[0], p0[1] + t * d[1])
