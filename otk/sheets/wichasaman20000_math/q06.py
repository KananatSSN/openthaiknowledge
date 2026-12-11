"""ข้อ 6 — a₁₅ = 8 · (−1/√2)¹⁴ = 8/2⁷ = 1/16.

The answer is a_n for a₁ and r = s/√2. ``solve`` uses r² = 1/2 exactly (n odd); ``check`` multiplies term by term."""

import math
from fractions import Fraction

PARAMS = {'a1': 8, 's': -1, 'n': 15}
ANSWER = Fraction(1, 16)
VARIANTS = [{'n': 9}, {'a1': 64, 'n': 11}, {'s': 1, 'n': 7}]


def solve(a1=8, s=-1, n=15):
    assert n % 2 == 1
    return a1 * Fraction(1, 2) ** ((n - 1) // 2)


def check(a1=8, s=-1, n=15):
    t = float(a1)
    for _ in range(n - 1):
        t *= s / math.sqrt(2)
    return t
