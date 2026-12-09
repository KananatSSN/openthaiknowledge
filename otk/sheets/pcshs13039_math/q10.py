"""ข้อ 1.10 — the bisector splits BC in the ratio of the sides: (2x − 1)/x = 3/2, x = 2.

The answer is x. With x = 2 the printed lengths make a flat triangle (3 + 2 = 5), so only the ratio is used. ``check`` tries
x in hundredths."""

from fractions import Fraction

PARAMS = {'be': 3, 'ec': 2, 'k': 2, 'c': -1}
ANSWER = 2
VARIANTS = [{'be': 5, 'ec': 3}, {'k': 3, 'c': -6}, {'be': 4, 'ec': 3, 'k': 2, 'c': -1}]


def solve(be=3, ec=2, k=2, c=-1):
    x = Fraction(-c * ec, k * ec - be)
    return int(x) if x.denominator == 1 else float(x)


def check(be=3, ec=2, k=2, c=-1):
    for i in range(1, 4000):
        x = Fraction(i, 100)
        if (k * x + c) * ec == x * be:                 # AB : AC = BE : EC
            return int(x) if x.denominator == 1 else float(x)
    return None
