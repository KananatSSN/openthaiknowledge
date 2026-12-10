"""ข้อ 14 — 19,500 cut to 11,700 baht is a 40% discount (option 3).

The answer is the percentage. ``check`` searches for the percentage in hundredths of a percent."""

from fractions import Fraction

PARAMS = {'part': 11700, 'whole': 19500}
ANSWER = 40
VARIANTS = [{'part': 13650}, {'whole': 15600}, {'part': 6000, 'whole': 8000}]


def solve(part=11700, whole=19500):
    v = Fraction((whole - part) * 100, whole)
    return int(v) if v.denominator == 1 else float(v)


def check(part=11700, whole=19500):
    for k in range(0, 1000001):
        if k * whole == (whole - part) * 10000:
            return k / 100 if k % 100 else k // 100
    return None
