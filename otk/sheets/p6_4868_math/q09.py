"""ข้อ 9 — 6% = 6 : 100 = 3 : 50 (option 3).

The answer is the ratio with second term 50 for p%. ``check`` scales by search."""

from fractions import Fraction

PARAMS = {'p': 6, 'den': 50}
ANSWER = (3, 50)
VARIANTS = [{'p': 8}, {'p': 4}, {'p': 10, 'den': 20}]


def solve(p=6, den=50):
    v = Fraction(p * den, 100)
    assert v.denominator == 1
    return (int(v), den)


def check(p=6, den=50):
    for a in range(0, 1000):
        if a * 100 == p * den:
            return (a, den)
    return None
