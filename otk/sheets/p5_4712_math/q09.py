"""ข้อ 9 — the 18 × 12 box holds 648 cm³, so it is 3 cm wide (option 1).

The answer is the missing edge, volume ÷ (product of the other two). ``check`` tries edges in tenths."""

from fractions import Fraction

PARAMS = {'V': 648, 'x': 18, 'y': 12}
ANSWER = 3
VARIANTS = [{'V': 1080}, {'y': 9}, {'V': 840, 'x': 14, 'y': 10}]


def solve(V=648, x=18, y=12):
    v = Fraction(V, x * y)
    return int(v) if v.denominator == 1 else float(v)


def check(V=648, x=18, y=12):
    for k in range(1, 1000001):
        if k * x * y == V * 10:
            return k // 10 if k % 10 == 0 else k / 10
    return None
