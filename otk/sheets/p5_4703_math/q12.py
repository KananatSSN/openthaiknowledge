"""ข้อ 12 — a rhombus of side 30.5 m and height 25.3 m has area 771.65 m² (option 3).

The answer is the area: base × height. ``check`` applies the shoelace formula to a slanted parallelogram with that base and height."""

from fractions import Fraction

PARAMS = {'base': 30.5, 'h': 25.3, 'k': 1, 'div': 1}
ANSWER = 771.65
VARIANTS = [{'base': 28.5}, {'h': 22.4}, {'base': 12.5, 'h': 9.6}]


def solve(base=30.5, h=25.3, k=1, div=1):
    v = Fraction(str(base)) * Fraction(str(h)) * k / div
    return int(v) if v.denominator == 1 else float(v)


def check(base=30.5, h=25.3, k=1, div=1):
    b, t, s = Fraction(str(base)), Fraction(str(h)), Fraction(3, 2)
    P = [(0, 0), (b, 0), (b + s, t), (s, t)]
    A = abs(sum(P[i][0] * P[(i + 1) % 4][1] - P[(i + 1) % 4][0] * P[i][1] for i in range(4))) / 2
    v = A * k / div
    return int(v) if v.denominator == 1 else float(v)
