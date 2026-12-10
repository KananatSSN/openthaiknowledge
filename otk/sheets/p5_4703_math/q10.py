"""ข้อ 10 — a rhombus with base 105 cm and height 50 cm has area 5,250 cm² (option 4).

The answer is the area: base × height. ``check`` applies the shoelace formula to a slanted parallelogram with that base and height."""

from fractions import Fraction

PARAMS = {'base': 105, 'h': 50, 'k': 1, 'div': 1}
ANSWER = 5250
VARIANTS = [{'base': 90}, {'h': 60}, {'base': 75, 'h': 40}]


def solve(base=105, h=50, k=1, div=1):
    v = Fraction(str(base)) * Fraction(str(h)) * k / div
    return int(v) if v.denominator == 1 else float(v)


def check(base=105, h=50, k=1, div=1):
    b, t, s = Fraction(str(base)), Fraction(str(h)), Fraction(3, 2)
    P = [(0, 0), (b, 0), (b + s, t), (s, t)]
    A = abs(sum(P[i][0] * P[(i + 1) % 4][1] - P[(i + 1) % 4][0] * P[i][1] for i in range(4))) / 2
    v = A * k / div
    return int(v) if v.denominator == 1 else float(v)
