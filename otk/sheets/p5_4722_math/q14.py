"""ข้อ 14 — 400 − 40% of 400 = 240 rai of cassava (option 3). The answer is the value of that expression.

The answer is the new price after the percentage change. ``check`` builds the change hundredth by hundredth, then applies it."""

from fractions import Fraction

PARAMS = {'base': 400, 'p': 40}
ANSWER = 240
VARIANTS = [{'p': 35}, {'base': 520}, {'base': 300, 'p': 15}]


def solve(base=400, p=40):
    v = Fraction(base * (100 - p), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=400, p=40):
    cut = Fraction(0)
    for _ in range(p):
        cut += Fraction(base, 100)
    v = base - cut
    return int(v) if v.denominator == 1 else float(v)
