"""ข้อ 52 — 1 card for the first prize, 9 + 9 for the second.

``check`` compares a card with each of the stubs."""
from fractions import Fraction as F

PARAMS = {'base': 10}                           # digits in use
ANSWER = F(19, 100)
VARIANTS = [{'base': 6}, {'base': 5}]


def solve(base=10):
    return F(2 * base - 1, base ** 2)


def check(base=10):
    card = (3, 4)
    return F(sum(a == card[0] or b == card[1] for a in range(base) for b in range(base)), base ** 2)
