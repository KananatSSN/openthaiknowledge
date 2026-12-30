"""ข้อ 25 — The base is 1400 ÷ 7 = 200 cm².

``check`` compares the time above the wall; t is the time until it is full."""
from fractions import Fraction

PARAMS = {'t': 60}
ANSWER = 12
VARIANTS = [{'t': 70}]


def solve(t=60):
    return Fraction(40 * t * 7, 40 * 35)


def check(t=60):
    # 35 minutes raise the level by 7 cm over the whole base
    return 7 + (t - 35) * 7 / 35

