"""ข้อ 19 — 2/4 · 1/5 = 1/10.

``check`` lists the 20 pairs."""
from fractions import Fraction
from itertools import product

PARAMS = {'tv': (2, 1, 1), 'fan': (1, 3, 1), 'grade': 0}
ANSWER = Fraction(1, 10)
VARIANTS = [{'grade': 1}, {'tv': (3, 1, 1)}, {'fan': (2, 2, 4)}]


def solve(tv=(2, 1, 1), fan=(1, 3, 1), grade=0):
    return Fraction(tv[grade], sum(tv)) * Fraction(fan[grade], sum(fan))


def check(tv=(2, 1, 1), fan=(1, 3, 1), grade=0):
    a, b = ([g for g, n in enumerate(row) for _ in range(n)] for row in (tv, fan))
    pairs = list(product(a, b))
    return Fraction(pairs.count((grade, grade)), len(pairs))
