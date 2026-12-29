"""ข้อ 24 — (8/27)² = (2/3)⁶ and (16/81)^(1/x) = (2/3)^(4/x), so x = 2/3 and y = 2.

``check`` takes logarithms."""
import math
from fractions import Fraction

PARAMS = {'cube': 3, 'power': 4, 'fourth': 4, 'times': 3}
ANSWER = 2
VARIANTS = [{'times': 6}, {'power': 8}, {'cube': 2}]


def solve(cube=3, power=4, fourth=4, times=3):
    return float(times * Fraction(fourth) / Fraction(cube * power, 2))


def check(cube=3, power=4, fourth=4, times=3):
    left = power * math.log(math.sqrt((2 / 3) ** cube))
    return times * math.log((2 / 3) ** fourth) / left
