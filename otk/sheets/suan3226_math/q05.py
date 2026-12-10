"""ข้อ 5 — 5,750 ÷ 46 × 218 = 27,250, so □ = 79,485 + 27,250 = 106,735.

The answer is □. ``check`` tries values near the answer."""

from fractions import Fraction

PARAMS = {'a': 5750, 'b': 46, 'c': 218, 'rhs': 79485}
ANSWER = 106735
VARIANTS = [{'rhs': 80000}, {'c': 200}, {'a': 4600}]


def solve(a=5750, b=46, c=218, rhs=79485):
    v = rhs + Fraction(a, b) * c
    return int(v) if v.denominator == 1 else float(v)


def check(a=5750, b=46, c=218, rhs=79485):
    v = rhs + a / b * c
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
