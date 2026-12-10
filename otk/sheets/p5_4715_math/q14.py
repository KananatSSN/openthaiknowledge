"""ข้อ 14 — 21 wa along the road and 9 wa deep: 189 square wa (option 2).

The answer is the area: base × height. ``check`` applies the shoelace formula to a slanted parallelogram with that base and height."""

from fractions import Fraction

PARAMS = {'base': 21, 'h': 9, 'k': 1, 'div': 1}
ANSWER = 189
VARIANTS = [{'base': 25}, {'h': 12}, {'base': 16, 'h': 7}]


def solve(base=21, h=9, k=1, div=1):
    v = Fraction(str(base)) * Fraction(str(h)) * k / div
    return int(v) if v.denominator == 1 else float(v)


def check(base=21, h=9, k=1, div=1):
    b, t, s = Fraction(str(base)), Fraction(str(h)), Fraction(3, 2)
    P = [(0, 0), (b, 0), (b + s, t), (s, t)]
    A = abs(sum(P[i][0] * P[(i + 1) % 4][1] - P[(i + 1) % 4][0] * P[i][1] for i in range(4))) / 2
    v = A * k / div
    return int(v) if v.denominator == 1 else float(v)
