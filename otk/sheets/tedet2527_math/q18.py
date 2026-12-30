"""ข้อ 18 — Each block turns by 30°.

``check`` lays the blocks until the ring closes; t is the 75°."""
from fractions import Fraction

PARAMS = {'t': 75}
ANSWER = 12
VARIANTS = [{'t': 80}]


def solve(t=75):
    return Fraction(360, 180 - 2 * t)


def check(t=75):
    turned, blocks = 0, 0
    while turned < 360:
        turned += 180 - t - t
        blocks += 1
    return blocks if turned == 360 else None

