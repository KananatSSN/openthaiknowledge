"""ข้อ 10 — 12 of 40.

``check`` finds the largest group in the table; c is the 12 students of group C."""
from fractions import Fraction

PARAMS = {'c': 12}
ANSWER = 30
VARIANTS = [{'c': 32}]


def solve(c=12):
    return Fraction(100 * c, 28 + c)


def check(c=12):
    groups = {'A': 2, 'B': 8, 'C': c, 'D': 11, 'E': 7}
    top = max(groups, key=groups.get)
    return Fraction(groups[top], sum(groups.values())) * 100

