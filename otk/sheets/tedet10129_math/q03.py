"""ข้อ 3 — Balls of 9 cm, six along the box.

``check`` tries the size of a ball in millimetres; w is the width."""
from fractions import Fraction

PARAMS = {'w': 27}
ANSWER = 54
VARIANTS = [{'w': 24}]


def solve(w=27):
    return Fraction(w, 3) * (18 // 3)


def check(w=27):
    return next(d * (18 // 3) / 10 for d in range(1, 999) if 3 * d == 10 * w)

