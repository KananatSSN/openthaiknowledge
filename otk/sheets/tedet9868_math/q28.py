"""ข้อ 28 — 51 rhombi on top with 204 matches, 50 below with 100.

``check`` adds two rhombi at a time; m is the number of matches."""
from fractions import Fraction

PARAMS = {'m': 304}
ANSWER = 101
VARIANTS = [{'m': 244}]


def solve(m=304):
    top = Fraction(m + 2, 6)
    return 2 * top - 1


def check(m=304):
    used, made = 4, 1
    while used + 6 <= m:
        # 4 matches for the next rhombus on top, 2 for the one below
        used += 6
        made += 2
    assert used == m
    return made

