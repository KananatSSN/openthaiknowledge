"""ข้อ 15 — The centre (r, s − r) is r from 3x − 4y = 0: |3r − 4y| = 5r gives y = 2r, so 3r = 6 and r = 2.

``check`` slides the centre along x + y = 6."""
import math
from fractions import Fraction

PARAMS = {'s': 6, 'p': 3, 'q': 4}
ANSWER = 2
VARIANTS = [{'s': 9}, {'p': 5, 'q': 12}, {'s': 10, 'p': 4, 'q': 3}]


def solve(s=6, p=3, q=4):
    h = math.isqrt(p * p + q * q)
    return s / (1 + Fraction(p + h, q))          # y = r(p + h)/q


def check(s=6, p=3, q=4):
    def gap(x):
        return abs(p * x - q * (s - x)) / math.hypot(p, q) - x
    lo, hi = 0.0, float(s)
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if gap(mid) > 0 else (lo, mid)
    return lo
