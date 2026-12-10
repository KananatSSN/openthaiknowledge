"""ข้อ 10 — the 12 × 9 box holds 1,296 cm³, so it is 12 cm tall (option 2).

The answer is the missing edge, volume ÷ (product of the other two). ``check`` tries edges in tenths."""

from fractions import Fraction

PARAMS = {'V': 1296, 'x': 12, 'y': 9}
ANSWER = 12
VARIANTS = [{'V': 1620}, {'y': 6}, {'V': 1050, 'x': 14, 'y': 5}]


def solve(V=1296, x=12, y=9):
    v = Fraction(V, x * y)
    return int(v) if v.denominator == 1 else float(v)


def check(V=1296, x=12, y=9):
    for k in range(1, 1000001):
        if k * x * y == V * 10:
            return k // 10 if k % 10 == 0 else k / 10
    return None
