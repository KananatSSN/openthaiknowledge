"""ข้อ 7 — 3/4 of 40 pupils are girls: 30 (option 3).

The answer is a/b of the total. ``check`` splits the total into b equal shares and counts them out."""

from fractions import Fraction

PARAMS = {'total': 40, 'a': 3, 'b': 4}
ANSWER = 30
VARIANTS = [{'total': 36}, {'a': 1}, {'total': 45, 'a': 2, 'b': 5}]


def solve(total=40, a=3, b=4):
    v = Fraction(total) * Fraction(a, b)
    return int(v) if v.denominator == 1 else float(v)


def check(total=40, a=3, b=4):
    share = Fraction(total, b)
    v = sum(share for _ in range(a))
    v = Fraction(v)
    return int(v) if v.denominator == 1 else float(v)
