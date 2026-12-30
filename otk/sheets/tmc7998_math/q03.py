"""ข้อ 3 — Every term below is half of the term above it, so the value is 2.

``check`` adds the fractions; k is the common factor in the lower denominators."""
from fractions import Fraction

PARAMS = {'k': 2}
ANSWER = 2
VARIANTS = [{'k': 5}]


def solve(k=2):
    return k


def check(k=2):
    return sum(Fraction(1, n) for n in range(1, 11)) / sum(Fraction(1, k * n) for n in range(1, 11))

