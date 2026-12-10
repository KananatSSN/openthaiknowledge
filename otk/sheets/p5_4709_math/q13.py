"""ข้อ 13 — a 150-baht profit on 600 baht is 25% (option 3).

The answer is the percentage. ``check`` searches for the percentage in hundredths of a percent."""

from fractions import Fraction

PARAMS = {'part': 150, 'whole': 600}
ANSWER = 25
VARIANTS = [{'part': 120}, {'whole': 750}, {'part': 54, 'whole': 450}]


def solve(part=150, whole=600):
    v = Fraction((part) * 100, whole)
    return int(v) if v.denominator == 1 else float(v)


def check(part=150, whole=600):
    for k in range(0, 1000001):
        if k * whole == (part) * 10000:
            return k / 100 if k % 100 else k // 100
    return None
