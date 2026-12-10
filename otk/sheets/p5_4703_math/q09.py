"""ข้อ 9 — the parallelogram in the figure has base 3 cm and height 5 cm: 15 cm² (option 4).

The answer is the area: base × height. ``check`` applies the shoelace formula to a slanted parallelogram with that base and height."""

from fractions import Fraction

PARAMS = {'base': 3, 'h': 5, 'k': 1, 'div': 1}
ANSWER = 15
VARIANTS = [{'base': 4}, {'h': 6}, {'base': 7, 'h': 3}]


def solve(base=3, h=5, k=1, div=1):
    v = Fraction(str(base)) * Fraction(str(h)) * k / div
    return int(v) if v.denominator == 1 else float(v)


def check(base=3, h=5, k=1, div=1):
    b, t, s = Fraction(str(base)), Fraction(str(h)), Fraction(3, 2)
    P = [(0, 0), (b, 0), (b + s, t), (s, t)]
    A = abs(sum(P[i][0] * P[(i + 1) % 4][1] - P[(i + 1) % 4][0] * P[i][1] for i in range(4))) / 2
    v = A * k / div
    return int(v) if v.denominator == 1 else float(v)
