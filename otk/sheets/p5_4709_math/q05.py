"""ข้อ 5 — a 45% profit on 500 baht is 225 baht (option 1).

The answer is the amount of the change. ``check`` works out the new price and subtracts."""

from fractions import Fraction

PARAMS = {'base': 500, 'p': 45}
ANSWER = 225
VARIANTS = [{'p': 30}, {'base': 800}, {'base': 640, 'p': 25}]


def solve(base=500, p=45):
    v = Fraction(base * p, 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=500, p=45):
    new = Fraction(base * (100 + p), 100)
    v = abs(new - base)
    return int(v) if v.denominator == 1 else float(v)
