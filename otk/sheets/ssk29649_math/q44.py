"""ข้อ 2.9 — (10 + b) × 5/2 = 60 gives b = 14.

The answer is the other parallel side. ``check`` tries lengths."""

from fractions import Fraction

PARAMS = {'area': 60, 'h': 5, 'a': 10}
ANSWER = 14
VARIANTS = [{'area': 80}, {'h': 4}, {'a': 6, 'area': 50}]


def solve(area=60, h=5, a=10):
    v = Fraction(2 * area, h) - a
    return int(v) if v.denominator == 1 else float(v)


def check(area=60, h=5, a=10):
    for i in range(1, 10 ** 4):
        b = Fraction(i, 2)
        if (a + b) * h / 2 == area:
            return int(b) if b.denominator == 1 else float(b)
    return None
