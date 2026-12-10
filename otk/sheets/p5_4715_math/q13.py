"""ข้อ 13 — area 30 cm² over a 4-cm base gives height 7.5 cm (option 4).

The answer is the height, area ÷ the known length. ``check`` tries lengths in tenths."""

from fractions import Fraction

PARAMS = {'A': 30, 'known': 4}
ANSWER = 7.5
VARIANTS = [{'A': 36}, {'known': 5}, {'A': 52, 'known': 8}]


def solve(A=30, known=4):
    v = Fraction(str(A)) / Fraction(str(known))
    return int(v) if v.denominator == 1 else float(v)


def check(A=30, known=4):
    for k in range(1, 1000001):
        if abs(k * known - A * 10) < 1e-9:
            return k // 10 if k % 10 == 0 else k / 10
    return None
