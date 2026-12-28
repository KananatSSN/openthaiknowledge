"""ข้อ 52 — 2x² + 3x − 5 = 0 has product of roots −5/2.

2x² − c + k(x − 1) = 0. ``check`` finds the roots."""
import math
from fractions import Fraction

PARAMS = {'c': 2, 'k': 3}
ANSWER = Fraction(-5, 2)
VARIANTS = [{'k': 5}, {'c': 7}, {'c': 1, 'k': 8}]


def solve(c=2, k=3):
    return Fraction(-(c + k), 2)


def check(c=2, k=3):
    d = math.sqrt(k * k + 8 * (c + k))
    return (-k + d) / 4 * ((-k - d) / 4)
