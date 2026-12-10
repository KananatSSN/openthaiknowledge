"""ข้อ 1 — a 400-baht profit on 1,600 baht is 25% (option 2).

The answer is the percentage. ``check`` searches for the percentage in hundredths of a percent."""

from fractions import Fraction

PARAMS = {'part': 400, 'whole': 1600}
ANSWER = 25
VARIANTS = [{'part': 480}, {'whole': 2000}, {'part': 90, 'whole': 600}]


def solve(part=400, whole=1600):
    v = Fraction((part) * 100, whole)
    return int(v) if v.denominator == 1 else float(v)


def check(part=400, whole=1600):
    for k in range(0, 1000001):
        if k * whole == (part) * 10000:
            return k / 100 if k % 100 else k // 100
    return None
