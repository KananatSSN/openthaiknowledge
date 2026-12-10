"""ข้อ 13 — a 1,800-baht chair sold for 1,440 baht is a 20% loss (option 2).

The answer is the percentage. ``check`` searches for the percentage in hundredths of a percent."""

from fractions import Fraction

PARAMS = {'part': 1440, 'whole': 1800}
ANSWER = 20
VARIANTS = [{'part': 1350}, {'whole': 2000}, {'part': 1020, 'whole': 1200}]


def solve(part=1440, whole=1800):
    v = Fraction((whole - part) * 100, whole)
    return int(v) if v.denominator == 1 else float(v)


def check(part=1440, whole=1800):
    for k in range(0, 1000001):
        if k * whole == (whole - part) * 10000:
            return k / 100 if k % 100 else k // 100
    return None
