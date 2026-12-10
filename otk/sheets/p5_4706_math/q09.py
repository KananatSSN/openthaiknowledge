"""ข้อ 9 — spending 1/4 of 500 baht leaves 375 baht (option 4).

The answer is what is left after taking a/b of the total. ``check`` splits the total into b equal shares and counts them out."""

from fractions import Fraction

PARAMS = {'total': 500, 'a': 1, 'b': 4}
ANSWER = 375
VARIANTS = [{'total': 600}, {'a': 3}, {'total': 450, 'a': 2, 'b': 5}]


def solve(total=500, a=1, b=4):
    v = Fraction(total) * (1 - Fraction(a, b))
    return int(v) if v.denominator == 1 else float(v)


def check(total=500, a=1, b=4):
    share = Fraction(total, b)
    v = sum(share for _ in range(b - a))
    v = Fraction(v)
    return int(v) if v.denominator == 1 else float(v)
