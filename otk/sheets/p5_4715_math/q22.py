"""ข้อ 22 — five plots of base 250 m and height 95 m cover 118,750 m².

The answer is the total area: base × height × 5. ``check`` applies the shoelace formula to a slanted parallelogram with that base and height."""

from fractions import Fraction

PARAMS = {'base': 250, 'h': 95, 'k': 5, 'div': 1}
ANSWER = 118750
VARIANTS = [{'k': 4}, {'h': 80}, {'base': 180, 'h': 60, 'k': 3}]


def solve(base=250, h=95, k=5, div=1):
    v = Fraction(str(base)) * Fraction(str(h)) * k / div
    return int(v) if v.denominator == 1 else float(v)


def check(base=250, h=95, k=5, div=1):
    b, t, s = Fraction(str(base)), Fraction(str(h)), Fraction(3, 2)
    P = [(0, 0), (b, 0), (b + s, t), (s, t)]
    A = abs(sum(P[i][0] * P[(i + 1) % 4][1] - P[(i + 1) % 4][0] * P[i][1] for i in range(4))) / 2
    v = A * k / div
    return int(v) if v.denominator == 1 else float(v)
