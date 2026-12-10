"""ข้อ 12 — 33,900 cut to 13,560 baht is a 60% discount (option 2).

The answer is the percentage. ``check`` searches for the percentage in hundredths of a percent."""

from fractions import Fraction

PARAMS = {'part': 13560, 'whole': 33900}
ANSWER = 60
VARIANTS = [{'part': 23730}, {'whole': 27120}, {'part': 3600, 'whole': 4800}]


def solve(part=13560, whole=33900):
    v = Fraction((whole - part) * 100, whole)
    return int(v) if v.denominator == 1 else float(v)


def check(part=13560, whole=33900):
    for k in range(0, 1000001):
        if k * whole == (whole - part) * 10000:
            return k / 100 if k % 100 else k // 100
    return None
