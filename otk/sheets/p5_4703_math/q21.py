"""ข้อ 21 — base 126 m and height 75 m give 9,450 m².

The answer is the area: base × height. ``check`` applies the shoelace formula to a slanted parallelogram with that base and height."""

from fractions import Fraction

PARAMS = {'base': 126, 'h': 75, 'k': 1, 'div': 1}
ANSWER = 9450
VARIANTS = [{'base': 140}, {'h': 60}, {'base': 85, 'h': 48}]


def solve(base=126, h=75, k=1, div=1):
    v = Fraction(str(base)) * Fraction(str(h)) * k / div
    return int(v) if v.denominator == 1 else float(v)


def check(base=126, h=75, k=1, div=1):
    b, t, s = Fraction(str(base)), Fraction(str(h)), Fraction(3, 2)
    P = [(0, 0), (b, 0), (b + s, t), (s, t)]
    A = abs(sum(P[i][0] * P[(i + 1) % 4][1] - P[(i + 1) % 4][0] * P[i][1] for i in range(4))) / 2
    v = A * k / div
    return int(v) if v.denominator == 1 else float(v)
