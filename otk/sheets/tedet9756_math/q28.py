"""ข้อ 28 — Half of A without the brick takes 6 s, so a = 12 and the brick is 3 s of water.

``check`` takes numbers for the flow; t is the 3 s."""
from fractions import Fraction

PARAMS = {'t': 3}
ANSWER = 16
VARIANTS = [{'t': 4}]


def solve(t=3):
    whole = 2 * (9 - 3)
    return whole + Fraction(whole, 6 - t)


def check(t=3):
    flow = 100                                   # cm³ per second
    upper = (9 - 3) * flow                       # the upper 12 cm hold no brick
    glass = upper * 24 // 12
    brick = glass // 2 - t * flow
    return Fraction(glass, flow) + Fraction(glass, brick)

