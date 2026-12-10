"""ข้อ 2 — boys are 8/15 of 450, so the girls are 7/15 of 450 = 210 (option 1).

The answer is what is left after taking a/b of the total. ``check`` splits the total into b equal shares and counts the rest."""

from fractions import Fraction

PARAMS = {'total': 450, 'a': 8, 'b': 15}
ANSWER = 210
VARIANTS = [{'a': 7}, {'total': 600}, {'total': 360, 'a': 5, 'b': 9}]


def solve(total=450, a=8, b=15):
    v = Fraction(total) * (1 - Fraction(a, b))
    return int(v) if v.denominator == 1 else float(v)


def check(total=450, a=8, b=15):
    share = total // b
    return share * (b - a) if share * b == total else None
