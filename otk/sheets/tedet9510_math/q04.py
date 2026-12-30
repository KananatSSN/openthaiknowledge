"""ข้อ 4 — 120 seconds.

``check`` lets the sound run; d is the way in metres."""
from fractions import Fraction

PARAMS = {'d': 40800}
ANSWER = 2
VARIANTS = [{'d': 61200}]


def solve(d=40800):
    return Fraction(d, 340 * 60)


def check(d=40800):
    seconds = 0
    while 340 * seconds < d:
        seconds += 1
    return seconds / 60

