"""ข้อ 19 — base 80 wa and height 40 wa give 3,200 square wa = 8 rai (option 4).

The answer is the area in rai (400 square wa = 1 rai): base × height ÷ 400. ``check`` applies the shoelace formula to a slanted parallelogram with that base and height."""

from fractions import Fraction

PARAMS = {'base': 80, 'h': 40, 'k': 1, 'div': 400}
ANSWER = 8
VARIANTS = [{'base': 100}, {'h': 60}, {'base': 50, 'h': 24}]


def solve(base=80, h=40, k=1, div=400):
    v = Fraction(str(base)) * Fraction(str(h)) * k / div
    return int(v) if v.denominator == 1 else float(v)


def check(base=80, h=40, k=1, div=400):
    b, t, s = Fraction(str(base)), Fraction(str(h)), Fraction(3, 2)
    P = [(0, 0), (b, 0), (b + s, t), (s, t)]
    A = abs(sum(P[i][0] * P[(i + 1) % 4][1] - P[(i + 1) % 4][0] * P[i][1] for i in range(4))) / 2
    v = A * k / div
    return int(v) if v.denominator == 1 else float(v)
