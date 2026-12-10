"""ข้อ 12 — selling 3/5 of 150 pomelos leaves 60 (option 1).

The answer is what is left after taking a/b of the total. ``check`` splits the total into b equal shares and counts them out."""

from fractions import Fraction

PARAMS = {'total': 150, 'a': 3, 'b': 5}
ANSWER = 60
VARIANTS = [{'total': 200}, {'a': 2}, {'total': 120, 'a': 1, 'b': 4}]


def solve(total=150, a=3, b=5):
    v = Fraction(total) * (1 - Fraction(a, b))
    return int(v) if v.denominator == 1 else float(v)


def check(total=150, a=3, b=5):
    share = Fraction(total, b)
    v = sum(share for _ in range(b - a))
    v = Fraction(v)
    return int(v) if v.denominator == 1 else float(v)
