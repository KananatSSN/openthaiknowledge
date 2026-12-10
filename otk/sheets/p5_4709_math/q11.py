"""ข้อ 11 — 1,400 baht interest on 28,000 baht is 5% (option 4).

The answer is the percentage. ``check`` searches for the percentage in hundredths of a percent."""

from fractions import Fraction

PARAMS = {'part': 1400, 'whole': 28000}
ANSWER = 5
VARIANTS = [{'part': 840}, {'whole': 35000}, {'part': 600, 'whole': 20000}]


def solve(part=1400, whole=28000):
    v = Fraction((part) * 100, whole)
    return int(v) if v.denominator == 1 else float(v)


def check(part=1400, whole=28000):
    for k in range(0, 1000001):
        if k * whole == (part) * 10000:
            return k / 100 if k % 100 else k // 100
    return None
