"""ข้อ 19 — area 152 cm² over a height of 9.5 cm gives base 16 cm (option 1).

The answer is the base, area ÷ the known length. ``check`` tries lengths in tenths."""

from fractions import Fraction

PARAMS = {'A': 152, 'known': 9.5}
ANSWER = 16
VARIANTS = [{'A': 171}, {'known': 8}, {'A': 87, 'known': 7.5}]


def solve(A=152, known=9.5):
    v = Fraction(str(A)) / Fraction(str(known))
    return int(v) if v.denominator == 1 else float(v)


def check(A=152, known=9.5):
    for k in range(1, 1000001):
        if abs(k * known - A * 10) < 1e-9:
            return k // 10 if k % 10 == 0 else k / 10
    return None
