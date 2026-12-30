"""ข้อ 11 — 35 : 7/8 = 40 and 35 : 5/6 = 42.

``check`` tries the denominators; n is the 35."""
from fractions import Fraction
from math import floor

PARAMS = {'n': 35}
ANSWER = 41
VARIANTS = [{'n': 25}]


def solve(n=35):
    low, high = Fraction(n * 8, 7), Fraction(n * 6, 5)
    return floor(low) + 1 if floor(low) + 1 < high else None


def check(n=35):
    out = [d for d in range(1, 500) if 5 * d < 6 * n and 8 * n < 7 * d and Fraction(n, d).numerator == n]
    return out[0] if len(out) == 1 else None

