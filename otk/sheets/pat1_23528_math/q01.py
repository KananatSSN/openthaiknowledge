"""ข้อ 1 — x + y = 2 and x + 2y = 3 give x = y = 1.

``check`` searches halves; r is the exponent of 5 on the right side."""
from fractions import Fraction

PARAMS = {'r': 3}
ANSWER = 1
VARIANTS = [{'r': 5}]


def solve(r=3):
    return 2 * 2 - r


def check(r=3):
    halves = [Fraction(k, 2) for k in range(-20, 21)]
    found = [x for x in halves for y in halves if x + y == 2 and x + 2 * y == r]
    assert len(found) == 1
    return float(found[0])
