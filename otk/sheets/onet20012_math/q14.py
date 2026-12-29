"""ข้อ 14 — 3 + 9 = 12 of the 45 forms: 4/15.

``check`` lists the forms."""
from fractions import Fraction

TABLE = ((5, 3, 1), (3, 8, 9), (1, 5, 10))
PARAMS = {'item': 1, 'places': (0, 2)}
ANSWER = Fraction(4, 15)
VARIANTS = [{'item': 2}, {'places': (0, 1)}, {'item': 0, 'places': (1,)}]


def solve(item=1, places=(0, 2)):
    return Fraction(sum(TABLE[item][p] for p in places), sum(map(sum, TABLE)))


def check(item=1, places=(0, 2)):
    forms = [(i, p) for i, row in enumerate(TABLE) for p, n in enumerate(row) for _ in range(n)]
    return Fraction(sum(i == item and p in places for i, p in forms), len(forms))
