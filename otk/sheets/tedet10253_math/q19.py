"""ข้อ 19 — Four times.

``check`` takes out the fruit; r is the number of apples left."""
from fractions import Fraction

PARAMS = {'r': 8}
ANSWER = 20
VARIANTS = [{'r': 10}]


def solve(r=8):
    return 5 * Fraction(r, 5 - 3)


def check(r=8):
    for n in range(5, 500, 5):
        apples = oranges = n
        while oranges:
            apples, oranges = apples - 3, oranges - 5
        if apples == r:
            return n
    return None

