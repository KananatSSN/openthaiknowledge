"""ข้อ 32 — of the 16 matrices, 3 have determinant 1 and 3 have −1, so 13 of 16 have 0 or 1.

``n`` allows entries 0, …, n. ``check`` counts by the value of the products ad and bc."""
from fractions import Fraction
from itertools import product

PARAMS = {'n': 1}
ANSWER = Fraction(13, 16)
VARIANTS = [{'n': 2}, {'n': 3}]


def solve(n=1):
    rows = list(product(range(n + 1), repeat=4))
    return Fraction(sum(a * d - b * c in (0, 1) for a, b, c, d in rows), len(rows))


def check(n=1):
    ways = {}
    for a in range(n + 1):
        for d in range(n + 1):
            ways[a * d] = ways.get(a * d, 0) + 1
    good = sum(w * (ways.get(p, 0) + ways.get(p - 1, 0)) for p, w in ways.items())
    return Fraction(good, (n + 1) ** 4)
