"""ข้อ 7 — 0.2 = 1/5 has an odd numerator, so (−1)^0.2 = −1, while 0, 2/5 and 4/5 have even ones and give 1.

The answer lists the options that differ from the most common value. ``check`` solves yᑫ = (−1)ᵖ over ±1."""
from collections import Counter
from fractions import Fraction

TENTHS = (0, 2, 4, 8)
PARAMS = {'tenths': TENTHS}
ANSWER = '2'
VARIANTS = [{'tenths': (2, 6, 4, 10)}, {'tenths': (0, 4, 8, 6)}]


def odd_one(values):
    common = Counter(values).most_common(1)[0][0]
    return ', '.join(str(i) for i, v in enumerate(values, 1) if v != common)


def solve(tenths=TENTHS):
    return odd_one([-1 if Fraction(t, 10).numerator % 2 else 1 for t in tenths])


def check(tenths=TENTHS):
    values = []
    for t in tenths:
        e = Fraction(t, 10)
        values.append(next(y for y in (1, -1) if y ** e.denominator == (-1) ** e.numerator))
    return odd_one(values)
