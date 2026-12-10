"""ข้อ 16 — 24 tiles with diagonals 10 and 12 cm cover 24 × 60 = 1,440 cm² (option 3).

The answer is k × d1 × d2 ÷ 2. ``check`` applies the shoelace formula to the rhombus with those diagonals."""

from fractions import Fraction

PARAMS = {'d1': 10, 'd2': 12, 'k': 24}
ANSWER = 1440
VARIANTS = [{'k': 30}, {'d1': 8}, {'d1': 14, 'd2': 9, 'k': 20}]


def solve(d1=10, d2=12, k=24):
    v = Fraction(str(d1)) * Fraction(str(d2)) / 2 * k
    return int(v) if v.denominator == 1 else float(v)


def check(d1=10, d2=12, k=24):
    p, q = Fraction(str(d1)) / 2, Fraction(str(d2)) / 2
    P = [(p, 0), (0, q), (-p, 0), (0, -q)]
    v = abs(sum(P[i][0] * P[(i + 1) % 4][1] - P[(i + 1) % 4][0] * P[i][1] for i in range(4))) / 2 * k
    return int(v) if v.denominator == 1 else float(v)
