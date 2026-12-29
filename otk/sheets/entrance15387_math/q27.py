"""ข้อ 27 — odd faces 1/9 and even faces 2/9: 1/9 + 6/9.

``check`` counts nine equal chances."""
from fractions import Fraction as F

PARAMS = {'k': 2}
ANSWER = F(7, 9)
VARIANTS = [{'k': 3}, {'k': 1}]


def solve(k=2):
    return F(1 + 3 * k, 3 + 3 * k)


def check(k=2):
    bag = [f for f in range(1, 7) for _ in range(1 if f % 2 else k)]
    return F(sum(f == 1 or f % 2 == 0 for f in bag), len(bag))
