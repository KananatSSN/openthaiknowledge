"""ข้อ 15 — a 425-baht discount is 25% of the old price, so the old price was (425/25) × 100 = 1,700 baht (option 4). The answer is the value of that expression. ``check`` searches for the price whose p% is the discount."""

from fractions import Fraction

PARAMS = {'cut': 425, 'p': 25}
ANSWER = 1700
VARIANTS = [{'p': 20}, {'cut': 360}, {'cut': 270, 'p': 15}]


def solve(cut=425, p=25):
    v = Fraction(cut * 100, p)
    return int(v) if v.denominator == 1 else float(v)


def check(cut=425, p=25):
    for x in range(1, 10000001):
        if x * p == cut * 100:
            return x
    return None
