"""ข้อ 22 — 8 is (2/3)³ of the apples.

``check`` takes the thirds away; n is the 8 apples."""
from fractions import Fraction

PARAMS = {'n': 8}
ANSWER = 27
VARIANTS = [{'n': 16}]


def solve(n=8):
    return n * 27 // 8


def check(n=8):
    for a in range(1, 1000):
        left = Fraction(a)
        for _ in range(3):
            left -= left / 3
        if left == n:
            return a
    return None

