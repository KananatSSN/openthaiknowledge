"""ข้อ 12 — saving 1/5 of 3,000 baht leaves 2,400 for 20 days: 120 baht a day (option 4).

The answer is (1 − a/b of the total) ÷ days. ``check`` deals the rest out a day at a time."""

from fractions import Fraction

PARAMS = {'total': 3000, 'a': 1, 'b': 5, 'days': 20}
ANSWER = 120
VARIANTS = [{'days': 24}, {'total': 4000}, {'total': 1800, 'a': 1, 'b': 3, 'days': 15}]


def solve(total=3000, a=1, b=5, days=20):
    v = Fraction(total) * (1 - Fraction(a, b)) / days
    return int(v) if v.denominator == 1 else float(v)


def check(total=3000, a=1, b=5, days=20):
    rest = total - total // b * a
    each = 0
    while rest >= days:
        rest -= days
        each += 1
    return each
