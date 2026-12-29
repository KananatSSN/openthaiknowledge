"""ข้อ 20 — 8x + 4y = 32 gives y = 8 − 2x, so V = x²y = 2x²(4 − x).

The answer is the k of V = 2x²(k − x). ``check`` finds the length y for one x."""
from fractions import Fraction

PARAMS = {'wire': 32}
ANSWER = 4
VARIANTS = [{'wire': 24}, {'wire': 48}, {'wire': 60}]


def solve(wire=32):
    return Fraction(wire, 8)


def check(wire=32):
    x = Fraction(1, 3)
    y = (wire - 8 * x) / 4                       # 8 edges x and 4 edges y
    return x * x * y / (2 * x * x) + x
