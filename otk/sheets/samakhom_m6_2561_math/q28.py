"""ข้อ 28 — 4 rows and 4 columns with 4 triples each, two long slants with 4 each and four with 1: 44/560 = 11/140.

``n`` is the 4. ``solve`` counts by the two end points; ``check`` tests every triple."""
from fractions import Fraction
from itertools import combinations
from math import comb, gcd

PARAMS = {'n': 4}
ANSWER = Fraction(11, 140)
VARIANTS = [{'n': 2}, {'n': 3}, {'n': 5}]


def solve(n):
    count = 0
    for dx in range(-n + 1, n):
        for dy in range(n):
            if dy > 0 or dx > 0:                          # each pair of ends once
                count += (n - abs(dx)) * (n - dy) * (gcd(dx, dy) - 1)
    return Fraction(count, comb(n * n, 3))


def check(n):
    P = [(x, y) for x in range(n) for y in range(n)]
    good = [(b[0] - a[0]) * (c[1] - a[1]) == (b[1] - a[1]) * (c[0] - a[0]) for a, b, c in combinations(P, 3)]
    return Fraction(sum(good), len(good))
