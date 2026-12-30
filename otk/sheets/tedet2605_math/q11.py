"""ข้อ 11 — a = √2/2 + 2√3 ≈ 0.707 + 3.46, so 100a ≈ 416.7.

``check`` adds the four terms; k is the 100."""
from fractions import Fraction
from math import floor

PARAMS = {'k': 100}
ANSWER = 417
VARIANTS = [{'k': 50}]


def solve(k=100):
    return round(k * (1.414 / 2 + 2 * 1.73))


def check(k=100):
    s, t = Fraction('1.414'), Fraction('1.73')
    a = 2 * s / 2 + t / 3 - s / 2 + 5 * t / 3
    return floor(k * a + Fraction(1, 2))

