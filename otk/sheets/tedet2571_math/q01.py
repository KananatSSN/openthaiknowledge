"""ข้อ 1 — Going back, n becomes 2n + 1; seven times from 1 gives 2⁸ − 1.

``check`` walks forward from every start; k is the 7 people."""
from fractions import Fraction

PARAMS = {'k': 7}
ANSWER = 255
VARIANTS = [{'k': 6}]


def solve(k=7):
    return 2 ** (k + 1) - 1


def check(k=7):
    for start in range(1, 2000):
        n = Fraction(start)
        for _ in range(k):
            n -= (n + 1) / 2
        if n == 1:
            return start
    return None

