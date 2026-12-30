"""ข้อ 6 — 7,000 baht are left.

``check`` takes notes until the sum is there; t is the money."""
from fractions import Fraction

PARAMS = {'t': 98000}
ANSWER = 140
VARIANTS = [{'t': 97000}]


def solve(t=98000):
    return Fraction(t - 79 * 1000 - 120 * 100, 50)


def check(t=98000):
    money, notes = 79 * 1000 + 120 * 100, 0
    while money < t:
        money += 50
        notes += 1
    return notes

