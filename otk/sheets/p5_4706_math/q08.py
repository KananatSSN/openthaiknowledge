"""ข้อ 8 — giving away 3/4 of 40 oranges leaves 10 (option 3).

The answer is what is left after taking a/b of the total. ``check`` splits the total into b equal shares and counts them out."""

from fractions import Fraction

PARAMS = {'total': 40, 'a': 3, 'b': 4}
ANSWER = 10
VARIANTS = [{'total': 48}, {'a': 1}, {'total': 45, 'a': 2, 'b': 5}]


def solve(total=40, a=3, b=4):
    v = Fraction(total) * (1 - Fraction(a, b))
    return int(v) if v.denominator == 1 else float(v)


def check(total=40, a=3, b=4):
    share = Fraction(total, b)
    v = sum(share for _ in range(b - a))
    v = Fraction(v)
    return int(v) if v.denominator == 1 else float(v)
