"""ข้อ 14 — 30% is 45 mangoes, so all of them are 45/30 × 100 = 150 (option 4).

The answer is the whole. The item asks for the way to compute it; the answer records the value of the keyed expression. ``check`` tries totals."""

from fractions import Fraction

PARAMS = {'p': 30, 'part': 45}
ANSWER = 150
VARIANTS = [{'part': 60}, {'p': 25}, {'p': 40, 'part': 18}]


def solve(p=30, part=45):
    v = Fraction(part * 100, p)
    return int(v) if v.denominator == 1 else float(v)


def check(p=30, part=45):
    for n in range(1, 100000):
        if n * p == part * 100:
            return n
    return None
