"""ข้อ 5 — a 48% profit on 3,900 baht is 1,872 baht (option 2).

The answer is the amount of the change. ``check`` works out the new price and subtracts."""

from fractions import Fraction

PARAMS = {'base': 3900, 'p': 48}
ANSWER = 1872
VARIANTS = [{'p': 35}, {'base': 4500}, {'base': 2600, 'p': 25}]


def solve(base=3900, p=48):
    v = Fraction(base * p, 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=3900, p=48):
    new = Fraction(base * (100 + p), 100)
    v = abs(new - base)
    return int(v) if v.denominator == 1 else float(v)
