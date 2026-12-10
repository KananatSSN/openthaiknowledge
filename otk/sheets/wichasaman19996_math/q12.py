"""ข้อ 12 — x² ≥ 0 always, so apart from x = 0 the sign is that of (3 − 2x)(x + 11) ≥ 0: −11 ≤ x ≤ 3/2,
the integers −11 to 1, thirteen of them.

The answer is how many integers satisfy x²(p − qx)(x + r) ≥ 0. ``check`` tests every integer in a window."""

import math
from fractions import Fraction

PARAMS = {'p': 3, 'q': 2, 'r': 11}
ANSWER = 13
VARIANTS = [{'r': 4}, {'p': 7, 'q': 3}, {'p': -5, 'q': 1, 'r': 2}]


def solve(p=3, q=2, r=11):
    # For q > 0, (p − qx)(x + r) ≥ 0 means x lies between the roots p/q and −r.
    lo, hi = sorted((Fraction(p, q), Fraction(-r)))
    inside = set(range(math.ceil(lo), math.floor(hi) + 1))
    return len(inside | {0})


def check(p=3, q=2, r=11):
    return sum(1 for x in range(-1000, 1000) if x * x * (p - q * x) * (x + r) >= 0)
