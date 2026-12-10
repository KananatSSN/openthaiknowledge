"""ข้อ 2 — 3/16 of 720 pages are read, so 13/16 of 720 = 585 are left (option 3).

The answer is what is left after taking a/b of the total. ``check`` splits the total into b equal shares and counts the rest."""

from fractions import Fraction

PARAMS = {'total': 720, 'a': 3, 'b': 16}
ANSWER = 585
VARIANTS = [{'a': 5}, {'total': 640}, {'total': 450, 'a': 2, 'b': 9}]


def solve(total=720, a=3, b=16):
    v = Fraction(total) * (1 - Fraction(a, b))
    return int(v) if v.denominator == 1 else float(v)


def check(total=720, a=3, b=16):
    share = total // b
    return share * (b - a) if share * b == total else None
