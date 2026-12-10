"""ข้อ 17 — area 168 cm² over a height of 12 cm gives length 14 cm (option 3).

The answer is the length, area ÷ the known length. ``check`` tries lengths in tenths."""

from fractions import Fraction

PARAMS = {'A': 168, 'known': 12}
ANSWER = 14
VARIANTS = [{'A': 204}, {'known': 8}, {'A': 135, 'known': 9}]


def solve(A=168, known=12):
    v = Fraction(str(A)) / Fraction(str(known))
    return int(v) if v.denominator == 1 else float(v)


def check(A=168, known=12):
    for k in range(1, 1000001):
        if abs(k * known - A * 10) < 1e-9:
            return k // 10 if k % 10 == 0 else k / 10
    return None
