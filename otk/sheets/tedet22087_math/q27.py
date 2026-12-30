"""ข้อ 27 — (4/9 − 4/25)h = 64/15.

``check`` lets the balls bounce; d is 15 times the difference."""
from fractions import Fraction

PARAMS = {'d': 64}
ANSWER = 15
VARIANTS = [{'d': 128}]


def solve(d=64):
    return Fraction(d, 15) / (Fraction(2, 3) ** 2 - Fraction(2, 5) ** 2)


def check(d=64):
    for h in range(1, 999):
        a = b = Fraction(h)
        for _ in range(2):
            a, b = a * 2 / 3, b * 4 / 10
        if a - b == Fraction(d, 15):
            return h

