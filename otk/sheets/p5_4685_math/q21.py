"""ข้อ 21 — a 15% loss on a 1,540-baht juicer is 231 baht.

The answer is the amount of the change. ``check`` works out the new price and subtracts."""

from fractions import Fraction

PARAMS = {'base': 1540, 'p': 15}
ANSWER = 231
VARIANTS = [{'p': 20}, {'base': 1800}, {'base': 960, 'p': 25}]


def solve(base=1540, p=15):
    v = Fraction(base * p, 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=1540, p=15):
    new = Fraction(base * (100 - p), 100)
    v = abs(new - base)
    return int(v) if v.denominator == 1 else float(v)
