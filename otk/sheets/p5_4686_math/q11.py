"""ข้อ 11 — 760 out of 800 is 760/800 × 100 = 95% (option 3). The answer is the value of that expression.

The answer is the percentage. ``check`` searches for the percentage in hundredths of a percent."""

from fractions import Fraction

PARAMS = {'part': 760, 'whole': 800}
ANSWER = 95
VARIANTS = [{'part': 640}, {'whole': 950}, {'part': 42, 'whole': 60}]


def solve(part=760, whole=800):
    v = Fraction((part) * 100, whole)
    return int(v) if v.denominator == 1 else float(v)


def check(part=760, whole=800):
    for k in range(0, 1000001):
        if k * whole == (part) * 10000:
            return k / 100 if k % 100 else k // 100
    return None
