"""ข้อ 75 — The numbers are 25 and 75, which differ by 50.

One is k times the other and they add to s. ``check`` searches for the pair."""
from fractions import Fraction

PARAMS = {'k': 3, 's': 100}
ANSWER = 50
VARIANTS = [{'k': 4}, {'s': 64}, {'k': 9, 's': 20}]


def solve(k=3, s=100):
    return Fraction(s * (k - 1), k + 1)


def check(k=3, s=100):
    small = next(n for n in range(1, s) if n * k == s - n)
    return s - small - small
