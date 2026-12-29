"""ข้อ 19 — 2 · 4! · 3! of the 7! orders keep each kind together: 2/35.

``check`` looks only at the places of the plates."""
from fractions import Fraction
from itertools import combinations
from math import factorial

PARAMS = {'plates': 4, 'bowls': 3}
ANSWER = Fraction(2, 35)
VARIANTS = [{'plates': 3}, {'bowls': 5}, {'plates': 2, 'bowls': 4}]


def solve(plates=4, bowls=3):
    return Fraction(2 * factorial(plates) * factorial(bowls), factorial(plates + bowls))


def check(plates=4, bowls=3):
    n = plates + bowls
    places = list(combinations(range(n), plates))
    good = [c for c in places if c[-1] - c[0] == plates - 1 and (c[0] == 0 or c[-1] == n - 1)]
    return Fraction(len(good), len(places))
