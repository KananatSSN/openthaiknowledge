"""ข้อ 14 — 90 cut to 72 baht is a 20% discount (option 3).

The answer is the percentage. ``check`` searches for the percentage in hundredths of a percent."""

from fractions import Fraction

PARAMS = {'part': 72, 'whole': 90}
ANSWER = 20
VARIANTS = [{'part': 63}, {'whole': 96}, {'part': 51, 'whole': 60}]


def solve(part=72, whole=90):
    v = Fraction((whole - part) * 100, whole)
    return int(v) if v.denominator == 1 else float(v)


def check(part=72, whole=90):
    for k in range(0, 1000001):
        if k * whole == (whole - part) * 10000:
            return k / 100 if k % 100 else k // 100
    return None
