"""ข้อ 11 — a rhombus of side 55 cm and height 28 cm has area 1,540 cm² (option 3).

The answer is the area: base × height. ``check`` applies the shoelace formula to a slanted parallelogram with that base and height."""

from fractions import Fraction

PARAMS = {'base': 55, 'h': 28, 'k': 1, 'div': 1}
ANSWER = 1540
VARIANTS = [{'base': 45}, {'h': 32}, {'base': 36, 'h': 24}]


def solve(base=55, h=28, k=1, div=1):
    v = Fraction(str(base)) * Fraction(str(h)) * k / div
    return int(v) if v.denominator == 1 else float(v)


def check(base=55, h=28, k=1, div=1):
    b, t, s = Fraction(str(base)), Fraction(str(h)), Fraction(3, 2)
    P = [(0, 0), (b, 0), (b + s, t), (s, t)]
    A = abs(sum(P[i][0] * P[(i + 1) % 4][1] - P[(i + 1) % 4][0] * P[i][1] for i in range(4))) / 2
    v = A * k / div
    return int(v) if v.denominator == 1 else float(v)
