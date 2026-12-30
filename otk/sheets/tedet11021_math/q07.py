"""ข้อ 7 — 6.3 and 9.7 litres.

``check`` makes a piece from every small part; a is the number of parts above 6 litres."""
from fractions import Fraction

PARAMS = {'a': 3}
ANSWER = 160
VARIANTS = [{'a': 5}]


def solve(a=3):
    return 10 * (6 + Fraction(a, 10) + 9 + Fraction(7, 10))


def check(a=3):
    # a tenth of a litre is one piece
    pieces = 0
    for litres, parts in ((6, a), (9, 7)):
        pieces += litres * 10 + parts
    return pieces

