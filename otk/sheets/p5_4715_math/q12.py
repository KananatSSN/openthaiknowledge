"""ข้อ 12 — base 35 cm and height 45 cm give 1,575 cm² (option 4).

The answer is the area: base × height. ``check`` applies the shoelace formula to a slanted parallelogram with that base and height."""

from fractions import Fraction

PARAMS = {'base': 35, 'h': 45, 'k': 1, 'div': 1}
ANSWER = 1575
VARIANTS = [{'base': 40}, {'h': 30}, {'base': 28, 'h': 25}]


def solve(base=35, h=45, k=1, div=1):
    v = Fraction(str(base)) * Fraction(str(h)) * k / div
    return int(v) if v.denominator == 1 else float(v)


def check(base=35, h=45, k=1, div=1):
    b, t, s = Fraction(str(base)), Fraction(str(h)), Fraction(3, 2)
    P = [(0, 0), (b, 0), (b + s, t), (s, t)]
    A = abs(sum(P[i][0] * P[(i + 1) % 4][1] - P[(i + 1) % 4][0] * P[i][1] for i in range(4))) / 2
    v = A * k / div
    return int(v) if v.denominator == 1 else float(v)
