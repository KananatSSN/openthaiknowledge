"""ข้อ 26 — 3k + 23 = 5k + 1, so k = 11.

``check`` takes the stones out; m is the 23 stones."""
from fractions import Fraction

PARAMS = {'m': 23}
ANSWER = 12
VARIANTS = [{'m': 31}]


def solve(m=23):
    k = Fraction(m - 1, 5 - 3)
    return (3 * k + m) - 4 * k


def check(m=23):
    for white in range(4, 1000, 4):
        times = white // 4
        black = 5 * times + 1
        if black - 3 * times == m:
            return abs(black - white)
    return None

