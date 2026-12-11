"""ข้อ 4 — 5ˣ(5 + 1 + 1/5) = 5ˣ · 31/5 = 155√5, so 5ˣ = 25√5 = 5^(5/2) and x = 5/2.

The answer is x for 5^(x+1) + 5ˣ + 5^(x−1) = R. ``check`` bisects on the original equation."""

import math
from fractions import Fraction

PARAMS = {'R': 155 * math.sqrt(5), 'e': Fraction(5, 2)}   # R written as 31 · 5^(e − 1)
ANSWER = Fraction(5, 2)
VARIANTS = [{'R': 31 * 5 ** 2, 'e': 3}, {'R': 31 / 5, 'e': 0}, {'R': 31 * 5 ** 0.5 / 25, 'e': Fraction(-1, 2)}]


def solve(R=155 * math.sqrt(5), e=Fraction(5, 2)):
    assert abs(R - 31 * 5 ** float(e - 1)) < 1e-9 * R
    return e                                          # 5ˣ = 5R/31 = 5^e


def check(R=155 * math.sqrt(5), e=Fraction(5, 2)):
    g = lambda x: 5 ** (x + 1) + 5 ** x + 5 ** (x - 1) - R
    lo, hi = -20.0, 20.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if g(mid) < 0 else (lo, mid)
    return lo
