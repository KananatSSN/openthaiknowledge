"""ข้อ 6 — (x − 1)² − 4 ≥ −4: below 0 it gives y ≥ 3, above 0 it gives y < 2.

``check`` solves for x at many values of y."""
from fractions import Fraction as F

PARAMS = {'c': 4}                               # the number on top
ANSWER = '1'
VARIANTS = [{'c': 8}]


def solve(c=4):
    return '1' if c == 4 else 'ไม่มี'           # the ranges start again at 2 + c/4


def check(c=4):
    ys = [F(k, 8) for k in range(-80, 81)]
    # (x − 1)² = 4 + c/(2 − y)
    got = {y for y in ys if y != 2 and 4 + F(c) / (2 - y) >= 0}
    said = ({y for y in ys if y < 2 or y >= 3}, {y for y in ys if y < 2 or y > 3}, {y for y in ys if y <= 2 or y >= 3},
            {y for y in ys if y <= 2 or y > 3})
    return ', '.join(str(i) for i, s in enumerate(said, 1) if s == got) or 'ไม่มี'
