"""ข้อ 1 — 6|x − 3| < 5x forces x > 0. For x ≥ 3: x < 18 (3 … 17, fifteen); for x < 3: x > 18/11 (x = 2): 16 in all.

The answer is how many integers satisfy p|x − h| < qx. ``solve`` splits at h; ``check`` tests every integer."""

import math
from fractions import Fraction

PARAMS = {'p': 6, 'h': 3, 'q': 5}
ANSWER = 16
VARIANTS = [{'h': 10}, {'p': 4, 'q': 3}, {'p': 9, 'h': 2, 'q': 2}]


def solve(p=6, h=3, q=5):
    assert p > q > 0 and h > 0
    hi = Fraction(p * h, p - q)                       # x ≥ h: (p − q)x < ph
    lo = Fraction(p * h, p + q)                       # x < h: ph < (p + q)x
    right = max(0, math.ceil(hi) - h)                 # h … ⌈hi⌉ − 1
    left = max(0, h - (math.floor(lo) + 1))           # ⌊lo⌋ + 1 … h − 1
    return right + left


def check(p=6, h=3, q=5):
    return sum(1 for x in range(-1000, 1001) if p * abs(x - h) < q * x)
