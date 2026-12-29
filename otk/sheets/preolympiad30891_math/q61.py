"""ข้อ 61 — (5x + 2)(x − 5) = 5x² − 23x − 10; the answer is the coefficients.

Roots −p/q and r. ``check`` uses the sum and product of the roots."""
from fractions import Fraction

PARAMS = {'p': 2, 'q': 5, 'r': 5}
ANSWER = (5, -23, -10)
VARIANTS = [{'r': 3}, {'p': 1, 'q': 4}, {'p': 3, 'q': 7, 'r': -2}]


def solve(p=2, q=5, r=5):
    return (q, p - q * r, -p * r)


def check(p=2, q=5, r=5):
    r1, r2 = Fraction(-p, q), Fraction(r)
    monic = (Fraction(1), -(r1 + r2), r1 * r2)
    return tuple(c * q for c in monic)
