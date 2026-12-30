"""ข้อ 3 — Sums of rationals are rational and rational + irrational is irrational; √2 + (−√2), √2 · √2 and 0 · √2 break the others: two.

``check`` works with numbers a + b√2, which are rational for b = 0; zero = False leaves 0 out of the universe."""
from itertools import product

PARAMS = {'zero': True}
ANSWER = 2
VARIANTS = [{'zero': False}]


def solve(zero=True):
    # without 0 also the last one holds
    return 2 if zero else 3


def check(zero=True):
    numbers = [(a, b) for a, b in product(range(-3, 4), repeat=2) if zero or (a, b) != (0, 0)]
    good = [True] * 5
    for (a, b), (c, d) in product(numbers, repeat=2):
        total, times = b + d == 0, a * d + b * c == 0           # is the sum / product rational?
        x, y = b == 0, d == 0
        rows = (not (x and y) or total, not (not x and not y) or not total, not (not x and not y) or not times,
                not (x and not y) or not total, not (x and not y) or not times)
        good = [p and q for p, q in zip(good, rows)]
    return sum(good)
