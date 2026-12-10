"""ข้อ 4 — a rhombus with perimeter 144 cm has sides of 36 cm (option 2).

The answer is the side of a rhombus with perimeter P. ``check`` tries sides in tenths."""

from fractions import Fraction

PARAMS = {'P': 144}
ANSWER = 36
VARIANTS = [{'P': 120}, {'P': 98}, {'P': 200}]


def solve(P=144):
    v = Fraction(str(P)) / 4
    return int(v) if v.denominator == 1 else float(v)


def check(P=144):
    for k in range(1, 100001):
        if 4 * k == round(P * 10):
            return k // 10 if k % 10 == 0 else k / 10
    return None
