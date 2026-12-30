"""ข้อ 24 — 189 cards up to 99 and 718 numbers of three digits.

``check`` lays the cards; c is the number of cards."""
from fractions import Fraction

PARAMS = {'c': 2343}
ANSWER = 817
VARIANTS = [{'c': 2253}]


def solve(c=2343):
    return 99 + Fraction(c - 9 - 180, 3)


def check(c=2343):
    k = used = 0
    while used < c:
        k += 1
        used += len(str(k))
    assert used == c
    return k

