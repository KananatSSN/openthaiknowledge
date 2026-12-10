"""ข้อ 12 — 15 laying hens out of 25 is 60% (option 4).

The answer is the percentage. ``check`` searches for the percentage in hundredths of a percent."""

from fractions import Fraction

PARAMS = {'part': 15, 'whole': 25}
ANSWER = 60
VARIANTS = [{'part': 10}, {'whole': 40}, {'part': 18, 'whole': 24}]


def solve(part=15, whole=25):
    v = Fraction((part) * 100, whole)
    return int(v) if v.denominator == 1 else float(v)


def check(part=15, whole=25):
    for k in range(0, 1000001):
        if k * whole == (part) * 10000:
            return k / 100 if k % 100 else k // 100
    return None
