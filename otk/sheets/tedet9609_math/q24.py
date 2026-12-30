"""ข้อ 24 — 8 A and 33 A after the first hour.

``check`` tries A; x is the second fee."""
from fractions import Fraction

PARAMS = {'x': 1850}
ANSWER = 50
VARIANTS = [{'x': 2100}]


def solve(x=1850):
    return Fraction(x - 600, (6 + 12 + 15) - (6 + 2))


def check(x=1850):
    for a in range(1, 500):
        fees = [0] + [a] * 6 + [2 * a] * 6 + [3 * a] * 6
        first = 600 - sum(fees[:8])
        if first + sum(fees[:7 + 6 + 5]) == x:
            return a

