"""ข้อ 2 — 450 out of 500 is 90% (option 4).

The answer is the percentage. ``check`` searches for the percentage in hundredths of a percent."""

from fractions import Fraction

PARAMS = {'part': 450, 'whole': 500}
ANSWER = 90
VARIANTS = [{'part': 400}, {'whole': 600}, {'part': 63, 'whole': 75}]


def solve(part=450, whole=500):
    v = Fraction((part) * 100, whole)
    return int(v) if v.denominator == 1 else float(v)


def check(part=450, whole=500):
    for k in range(0, 1000001):
        if k * whole == (part) * 10000:
            return k / 100 if k % 100 else k // 100
    return None
