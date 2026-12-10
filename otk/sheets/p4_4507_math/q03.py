"""ข้อ 3 — 35/5 = 7 (option 2).

Each option is (numerator, denominator). The answer is the 1-based option equal to the whole number w. ``check`` multiplies out instead of dividing."""

from fractions import Fraction

PARAMS = {'opts': [(21, 7), (35, 5), (40, 10), (49, 8)], 'w': 7}
ANSWER = 2
VARIANTS = [{'w': 3}, {'w': 4}, {'opts': [(21, 7), (35, 5), (40, 10), (48, 8)], 'w': 6}]


def solve(opts=[(21, 7), (35, 5), (40, 10), (49, 8)], w=7):
    ok = [i + 1 for i, (a, b) in enumerate(opts) if Fraction(a, b) == w]
    return ok[0] if len(ok) == 1 else None


def check(opts=[(21, 7), (35, 5), (40, 10), (49, 8)], w=7):
    ok = [i + 1 for i, (a, b) in enumerate(opts) if a == w * b]
    return ok[0] if len(ok) == 1 else None
