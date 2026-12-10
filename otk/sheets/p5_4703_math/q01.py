"""ข้อ 1 — a rhombus with perimeter 24 m has sides of 6 m (option 4).

The answer is the side of a rhombus with perimeter P. ``check`` tries sides in tenths."""

from fractions import Fraction

PARAMS = {'P': 24}
ANSWER = 6
VARIANTS = [{'P': 32}, {'P': 18}, {'P': 50}]


def solve(P=24):
    v = Fraction(str(P)) / 4
    return int(v) if v.denominator == 1 else float(v)


def check(P=24):
    for k in range(1, 100001):
        if 4 * k == round(P * 10):
            return k // 10 if k % 10 == 0 else k / 10
    return None
