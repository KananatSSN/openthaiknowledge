"""ข้อ 7 — a 15% profit on a 3,800-baht fan is 570 baht (option 4).

The answer is the amount of the change. ``check`` works out the new price and subtracts."""

from fractions import Fraction

PARAMS = {'base': 3800, 'p': 15}
ANSWER = 570
VARIANTS = [{'p': 20}, {'base': 4400}, {'base': 2600, 'p': 25}]


def solve(base=3800, p=15):
    v = Fraction(base * p, 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=3800, p=15):
    new = Fraction(base * (100 + p), 100)
    v = abs(new - base)
    return int(v) if v.denominator == 1 else float(v)
