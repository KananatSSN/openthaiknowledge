"""ข้อ 16 — 25 ≤ x² < 66, so |x| = 5, 6, 7, 8: eight numbers.

``check`` tests whole numbers; c is the 66."""
from fractions import Fraction

PARAMS = {'c': 66}
ANSWER = 8
VARIANTS = [{'c': 40}]


def solve(c=66):
    return 2 * sum(25 <= x * x < c for x in range(0, c))


def check(c=66):
    return sum(Fraction((x * x - 25) * (x * x + 20), (x * x - c) * (x * x + 23)) <= 0 for x in range(-200, 201) if x * x != c)
