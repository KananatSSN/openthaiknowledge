"""ข้อ 9 — 66 of 165 pages is 40% (option 2).

The answer is the percentage. ``check`` searches for the percentage in hundredths of a percent."""

from fractions import Fraction

PARAMS = {'part': 66, 'whole': 165}
ANSWER = 40
VARIANTS = [{'part': 99}, {'whole': 264}, {'part': 45, 'whole': 180}]


def solve(part=66, whole=165):
    v = Fraction((part) * 100, whole)
    return int(v) if v.denominator == 1 else float(v)


def check(part=66, whole=165):
    for k in range(0, 1000001):
        if k * whole == (part) * 10000:
            return k / 100 if k % 100 else k // 100
    return None
