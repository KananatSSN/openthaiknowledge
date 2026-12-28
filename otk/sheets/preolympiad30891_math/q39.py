"""ข้อ 39 — 4x − 3 ≥ |2x + 5| needs 4x − 3 ≥ 2x + 5, x ≥ 4, so only 4 works.

x − c ≥ |2x + k| − 3x; the answer lists the options that satisfy it. ``check`` substitutes."""
from fractions import Fraction

PARAMS = {'c': 3, 'k': 5}
ANSWER = (4,)
VARIANTS = [{'k': 1}, {'c': 0, 'k': 1}, {'c': 1, 'k': 0}]
OPTIONS = (Fraction(1, 4), Fraction(1, 2), Fraction(2), Fraction(4))


def solve(c=3, k=5):
    # −(4x − c) ≤ 2x + k ≤ 4x − c
    return tuple(x for x in OPTIONS if 2 * x >= c + k and 6 * x >= c - k)


def check(c=3, k=5):
    return tuple(x for x in OPTIONS if x - c >= abs(2 * x + k) - 3 * x)
