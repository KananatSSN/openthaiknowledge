"""ข้อ 1.3 — four tests averaging 75% total 300%; the first three give 210%, so the fourth is 90% = 72 marks: full marks 80.

The answer is the full mark. ``check`` tries full marks."""

from fractions import Fraction

PARAMS = {'pcts': (50, 70, 90), 'avg': 75, 'fourth': 72}
ANSWER = 80
VARIANTS = [{'fourth': 81}, {'avg': 70, 'fourth': 49}, {'pcts': (60, 70, 80), 'avg': 75, 'fourth': 63}]


def solve(pcts=(50, 70, 90), avg=75, fourth=72):
    p4 = 4 * avg - sum(pcts)
    v = Fraction(fourth * 100, p4)
    return int(v) if v.denominator == 1 else float(v)


def check(pcts=(50, 70, 90), avg=75, fourth=72):
    for full in range(1, 10 ** 4):
        if Fraction(sum(pcts), 100) * full + fourth == Fraction(4 * avg, 100) * full:
            return full
    return None
