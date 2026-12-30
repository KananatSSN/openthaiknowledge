"""ข้อ 29 — The parts alternate: √3 − 1 and (√3 − 1)/2, so a = −1/2 and b = 1/2.

``check`` goes through all steps with exact numbers; n is the 2020."""
from fractions import Fraction
from math import floor

PARAMS = {'n': 2020}
ANSWER = 3
VARIANTS = [{'n': 2021}]


def solve(n=2020):
    return 3 if n % 2 == 0 else 12


def check(n=2020):
    a, b = Fraction(-1), Fraction(1)        # a + b root 3
    for _ in range(n - 1):
        d = a * a - 3 * b * b
        a, b = a / d, -b / d
        a -= floor(a + b * Fraction(1732050807568877, 10 ** 15))
    return -12 * a * b

