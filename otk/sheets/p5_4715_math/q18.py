"""ข้อ 18 — area 500 cm² over a 25-cm base gives height 20 cm (option 4).

The answer is the height, area ÷ the known length. ``check`` tries lengths in tenths."""

from fractions import Fraction

PARAMS = {'A': 500, 'known': 25}
ANSWER = 20
VARIANTS = [{'A': 450}, {'known': 20}, {'A': 345, 'known': 15}]


def solve(A=500, known=25):
    v = Fraction(str(A)) / Fraction(str(known))
    return int(v) if v.denominator == 1 else float(v)


def check(A=500, known=25):
    for k in range(1, 1000001):
        if abs(k * known - A * 10) < 1e-9:
            return k // 10 if k % 10 == 0 else k / 10
    return None
