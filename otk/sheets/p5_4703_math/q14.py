"""ข้อ 14 — ten tiles of base 26 cm and height 16 cm cover 4,160 cm² (option 3).

The answer is the total area: base × height × 10. ``check`` applies the shoelace formula to a slanted parallelogram with that base and height."""

from fractions import Fraction

PARAMS = {'base': 26, 'h': 16, 'k': 10, 'div': 1}
ANSWER = 4160
VARIANTS = [{'k': 12}, {'h': 18}, {'base': 20, 'h': 15, 'k': 8}]


def solve(base=26, h=16, k=10, div=1):
    v = Fraction(str(base)) * Fraction(str(h)) * k / div
    return int(v) if v.denominator == 1 else float(v)


def check(base=26, h=16, k=10, div=1):
    b, t, s = Fraction(str(base)), Fraction(str(h)), Fraction(3, 2)
    P = [(0, 0), (b, 0), (b + s, t), (s, t)]
    A = abs(sum(P[i][0] * P[(i + 1) % 4][1] - P[(i + 1) % 4][0] * P[i][1] for i in range(4))) / 2
    v = A * k / div
    return int(v) if v.denominator == 1 else float(v)
