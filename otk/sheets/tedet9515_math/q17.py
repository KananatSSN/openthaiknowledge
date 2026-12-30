"""ข้อ 17 — One lap is 105 cm; 2x² + x = 210 for x = 10.

``check`` tries the minutes; k is the number of laps."""
from fractions import Fraction
from math import sqrt

PARAMS = {'k': 2}
ANSWER = 3
VARIANTS = [{'k': 6}]


def solve(k=2):
    return (sqrt(1 + 8 * 105 * k) - 1) / 4 - 7


def check(k=2):
    return next(Fraction(i, 10) - 7 for i in range(70, 900) if 2 * Fraction(i, 10) ** 2 + Fraction(i, 10) == k * (2 * 7 * 7 + 7))

