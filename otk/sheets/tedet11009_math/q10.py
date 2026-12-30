"""ข้อ 10 — 0.2 mg for each litre.

``check`` builds the amount from the columns of the table; c is the 38."""
from fractions import Fraction

PARAMS = {'c': 38}
ANSWER = 190
VARIANTS = [{'c': 48}]


def solve(c=38):
    return 5 * c


def check(c=38):
    table = ((156, 78), (48, 24), (24, 12), (14, 7))
    left, litres = Fraction(10 * c), Fraction(0)
    for m, v in table:
        k = left // m
        left, litres = left - k * m, litres + k * v
    return litres + left * Fraction(7, 14)

