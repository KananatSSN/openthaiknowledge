"""ข้อ 6 — 48 sweets.

``check`` deals them out; n is the number in a bag."""
from fractions import Fraction

PARAMS = {'n': 12}
ANSWER = 16
VARIANTS = [{'n': 15}]


def solve(n=12):
    return Fraction(4 * n, 3)


def check(n=12):
    piles = [0, 0, 0]
    for k in range(4 * n):
        piles[k % 3] += 1
    assert len(set(piles)) == 1
    return piles[0]

