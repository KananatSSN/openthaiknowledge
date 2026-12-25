"""ข้อ 19 — a colour (13), two of its four shirts (6) and one of the 48 others: 3744 of 22100 = 72/425.

``colours`` and ``each`` are the 13 and 4. ``check`` picks the shirts one after another."""
from fractions import Fraction
from math import comb

PARAMS = {'colours': 13, 'each': 4}
ANSWER = Fraction(72, 425)
VARIANTS = [{'colours': 2}, {'each': 2}, {'colours': 5, 'each': 3}]


def solve(colours, each):
    n = colours * each
    return Fraction(colours * comb(each, 2) * (n - each), comb(n, 3))


def check(colours, each):
    n = colours * each
    # the odd one out comes first, second or third
    same = Fraction(each - 1, n - 1) * Fraction(n - each, n - 2)
    other = Fraction(n - each, n - 1) * Fraction(2 * (each - 1), n - 2)
    return same + other
