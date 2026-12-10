"""ข้อ 10 — width : length = 4 : 7 and width 24 = 4 × 6, so the length is 7 × 6 = 42 (option 3).

The answer is the length. The item asks for the way to compute it; the answer records the value of the keyed expression. ``check`` tries lengths."""

from fractions import Fraction

PARAMS = {'w': 4, 'ln': 7, 'W': 24}
ANSWER = 42
VARIANTS = [{'W': 36}, {'ln': 9}, {'w': 3, 'ln': 5, 'W': 27}]


def solve(w=4, ln=7, W=24):
    v = Fraction(ln * W, w)
    return int(v) if v.denominator == 1 else float(v)


def check(w=4, ln=7, W=24):
    for L in range(1, 100000):
        if L * w == W * ln:
            return L
    return None
