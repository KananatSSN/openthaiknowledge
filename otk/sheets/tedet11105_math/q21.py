"""ข้อ 21 — A ◆ B is 2 B, so the bracket is 256.

``check`` works from left to right; n is the last number."""
from fractions import Fraction

PARAMS = {'n': 128}
ANSWER = 768
VARIANTS = [{'n': 144}]


def solve(n=128):
    a = 2 * n
    return Fraction(a * 192, a - 192)


def check(n=128):
    a = 1
    for b in range(2, n + 1):
        a = (a + b) - (a - b)
    return a * 192 / (a - 192)

