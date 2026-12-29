"""ข้อ 17 — square and add: (4/3)sin²B + (1/2)cos²B = 1 gives sin²B = 3/5.

``check`` finds B by halving."""
from fractions import Fraction as F
from math import cos, pi, sin, tan

PARAMS = {'p': F(4, 3), 'q': F(1, 2)}           # the squares of the two ratios
ANSWER = 1.5
VARIANTS = [{'p': F(3, 2)}, {'q': F(1, 4)}]


def solve(p=F(4, 3), q=F(1, 2)):
    return (1 - q) / (p - 1)


def check(p=F(4, 3), q=F(1, 2)):
    lo, hi = 0.0, pi / 2
    for _ in range(100):
        b = (lo + hi) / 2
        lo, hi = (b, hi) if float(p) * sin(b) ** 2 + float(q) * cos(b) ** 2 < 1 else (lo, b)
    return tan(lo) ** 2
