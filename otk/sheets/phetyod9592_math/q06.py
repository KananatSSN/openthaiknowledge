"""ข้อ 6 — The numerator squared is 2√5 + 2, so the fraction is √2, and N = √2 − (√2 − 1) = 1.

``check`` computes N as printed."""
from math import sqrt

PARAMS = {'n': 5}
ANSWER = 1
VARIANTS = [{'n': 6}]


def solve(n=5):
    return sqrt((2 * sqrt(n) + 2 * sqrt(n - 4)) / (sqrt(n) + 1)) - (sqrt(2) - 1)


def check(n=5):
    return (sqrt(sqrt(n) + 2) + sqrt(sqrt(n) - 2)) / sqrt(sqrt(n) + 1) - sqrt(3 - 2 * sqrt(2))
