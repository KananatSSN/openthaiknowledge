"""ชุดเสริม ข้อ 2 — diagram n has 3n + 1 dots, so 3565 dots is diagram 1188 (option 2).

The answer is the diagram number. ``check`` counts up."""

from fractions import Fraction

PARAMS = {'dots': 3565}
ANSWER = 1188
VARIANTS = [{'dots': 301}, {'dots': 4}, {'dots': 1000}]


def solve(dots=3565):
    v = Fraction(dots - 1, 3)
    return int(v) if v.denominator == 1 else None


def check(dots=3565):
    n, d = 1, 4
    while d < dots:
        n += 1
        d += 3
    return n if d == dots else None
