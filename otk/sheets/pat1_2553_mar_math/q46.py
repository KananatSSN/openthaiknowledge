"""ข้อ 46 — each small pile has gcd(221, 260) = 13 stones: 17 + 20 = 37 piles.

The printed "largest number" is the size of a pile. ``black`` and ``white`` are the two piles. ``check`` tries the sizes."""
from math import gcd

PARAMS = {'black': 221, 'white': 260}
ANSWER = 37
VARIANTS = [{'black': 195}, {'black': 48, 'white': 36}, {'white': 221}]


def solve(black, white):
    return (black + white) // gcd(black, white)


def check(black, white):
    size = max(k for k in range(1, min(black, white) + 1) if black % k == 0 and white % k == 0)
    return black // size + white // size
