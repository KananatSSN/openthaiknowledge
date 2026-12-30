"""ข้อ 17 — Back from 10: 22, 42, 60.

``check`` shares out every number; r is the 10 left over."""
from fractions import Fraction

PARAMS = {'r': 10}
ANSWER = 60
VARIANTS = [{'r': 16}]


def solve(r=10):
    left = 2 * (r + 1)
    left = 2 * (left - 1)
    return (left + 3) * Fraction(4, 3)


def check(r=10):
    for n in range(1, 1000):
        x = Fraction(n)
        x -= x / 4 + 3
        x -= x / 2 - 1
        x -= x / 2 + 1
        if x == r:
            return n
    return None

