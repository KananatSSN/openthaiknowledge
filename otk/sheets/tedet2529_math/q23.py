"""ข้อ 23 — 7A ≥ 170.

``check`` looks for integers below A; s is the 170."""
from fractions import Fraction
from math import ceil

PARAMS = {'s': 170}
ANSWER = 25
VARIANTS = [{'s': 190}]


def solve(s=170):
    return ceil(Fraction(s, 7))


def check(s=170):
    A = 0
    while True:
        rest = s - 3 * A                         # B + C + D + E, as equal as possible
        parts = [(rest + k) // 4 for k in range(4)]
        if max(parts) <= A:
            return A
        A += 1

