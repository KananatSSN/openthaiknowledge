"""ข้อ 1.3 — m = 700 + 20 + 8 = 728 and m/8 = 91.

The answer is m/8. ``check`` divides the products."""

from fractions import Fraction

PARAMS = {'parts': (700, 20, 8), 'k': 25, 'q': 8}
ANSWER = 91
VARIANTS = [{'q': 7}, {'parts': (600, 40, 8)}, {'k': 13, 'q': 4}]


def solve(parts=(700, 20, 8), k=25, q=8):
    v = Fraction(sum(parts), q)
    return int(v) if v.denominator == 1 else float(v)


def check(parts=(700, 20, 8), k=25, q=8):
    v = Fraction(sum(p * k for p in parts), k) / q
    return int(v) if v.denominator == 1 else float(v)
