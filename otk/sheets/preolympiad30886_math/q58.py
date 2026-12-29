"""ข้อ 58 — 5ab = 1 and (a + b)(1 + ab) = 6 give a + b = 5 and a² + b² = 25 − 2/5 = 123/5.

6 is ``s``. ``check`` solves for a and b."""
import math
from fractions import Fraction

PARAMS = {'s': 6}
ANSWER = Fraction(123, 5)
VARIANTS = [{'s': 12}, {'s': 3}, {'s': 18}]


def solve(s=6):
    total = Fraction(s) / Fraction(6, 5)
    return total * total - Fraction(2, 5)


def check(s=6):
    p = 0.2
    lo, hi = math.sqrt(p), 1000.0                # a ≥ b, and a + p/a grows with a
    for _ in range(200):
        a = (lo + hi) / 2
        b = p / a
        lo, hi = (a, hi) if a + b + a * a * b + a * b * b < s else (lo, a)
    return a * a + b * b
