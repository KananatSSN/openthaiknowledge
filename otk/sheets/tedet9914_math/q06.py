"""ข้อ 6 — x = a/2 is forbidden for a = ±2.

``check`` scans the values of a; k is the 1 of x ± 1."""
from fractions import Fraction

PARAMS = {'k': 1}
ANSWER = 4
VARIANTS = [{'k': 3}]


def solve(k=1):
    return 2 * k + 2 * k


def check(k=1):
    total = 0
    for a in range(-40, 41):
        x = Fraction(a, 2)                   # the only candidate
        if x + k == 0 or x - k == 0:
            total += abs(a)
    return total

