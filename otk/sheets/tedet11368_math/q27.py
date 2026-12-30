"""ข้อ 27 — 990 ÷ 45.

``check`` lays stone after stone; w is the width."""
from fractions import Fraction

PARAMS = {'w': 970}
ANSWER = 22
VARIANTS = [{'w': 1015}]


def solve(w=970):
    return Fraction(w + 20, 25 + 20)


def check(w=970):
    stones, at = 1, 25
    while at < w:
        at += 20 + 25
        stones += 1
    return stones if at == w else None

