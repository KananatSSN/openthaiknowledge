"""ข้อ 8 — with u = 2ˣ: (u − 1)(u² − 8) = 0; x > 0 leaves u = 2√2, x = 1.5, in [1, 2).

8 is ``k``. ``check`` uses bisection."""
import math
from fractions import Fraction

PARAMS = {'k': 8}
ANSWER = Fraction(3, 2)
VARIANTS = [{'k': 2}, {'k': 32}, {'k': 16}]


def solve(k):
    return math.log2(k) / 2


def check(k):
    lo, hi = 1e-6, 10.0
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if 8 ** x + k < 4 ** x + k * 2 ** x else (lo, x)
    return lo
