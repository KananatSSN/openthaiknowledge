"""ข้อ 6 — 3 and 5.

``check`` tries all pairs; r is the result in sixths."""
from fractions import Fraction
from itertools import product

PARAMS = {'r': 10}
ANSWER = 8
VARIANTS = [{'r': 9}]


def solve(r=10):
    # star − triangle = r − 12, both below 6
    d = r - 12
    return 5 + 5 - abs(d)


def check(r=10):
    return max(s + t for s, t in product(range(1, 6), repeat=2) if Fraction(36 + s, 6) - Fraction(24 + t, 6) == Fraction(r, 6))

