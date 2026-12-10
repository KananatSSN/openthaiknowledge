"""ข้อ 7 — width : length = 4 : 5 with length 20 gives width 16 (option 2).

The answer is the width. ``check`` tries widths."""

from fractions import Fraction

PARAMS = {'w': 4, 'ln': 5, 'L': 20}
ANSWER = 16
VARIANTS = [{'L': 35}, {'w': 3, 'L': 25}, {'w': 2, 'ln': 3, 'L': 18}]


def solve(w=4, ln=5, L=20):
    v = Fraction(w * L, ln)
    return int(v) if v.denominator == 1 else float(v)


def check(w=4, ln=5, L=20):
    for W in range(1, 10000):
        if W * ln == w * L:
            return W
    return None
