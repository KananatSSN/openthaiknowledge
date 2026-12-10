"""ข้อ 19 — April 12 and May 15 of a 50 million total leave 23 million for June and July; July is 11 more, so June is 6 and April is 12 ÷ 6 = 2 times June (option 3).

The answer is April ÷ June in millions. ``check`` tries June values."""

from fractions import Fraction

PARAMS = {'apr': 12, 'may': 15, 'total': 50, 'more': 11}
ANSWER = 2
VARIANTS = [{'more': 7}, {'apr': 15, 'may': 12}, {'apr': 9, 'may': 16, 'total': 40, 'more': 3}]


def solve(apr=12, may=15, total=50, more=11):
    jun = Fraction(total - apr - may - more, 2)
    v = apr / jun
    return int(v) if v.denominator == 1 else float(v)


def check(apr=12, may=15, total=50, more=11):
    for j in range(1, total):
        if apr + may + j + j + more == total:
            v = Fraction(apr, j)
            return int(v) if v.denominator == 1 else float(v)
    return None
