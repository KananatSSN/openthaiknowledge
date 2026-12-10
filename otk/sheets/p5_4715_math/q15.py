"""ข้อ 15 — base 120 m and height ¾ of it (90 m) give 10,800 m² (option 1).

The answer is base × (a/b of the base). ``check`` uses the shoelace formula on a slanted parallelogram."""

from fractions import Fraction

PARAMS = {'base': 120, 'a': 3, 'b': 4}
ANSWER = 10800
VARIANTS = [{'base': 80}, {'a': 1, 'b': 2}, {'base': 60, 'a': 2, 'b': 3}]


def solve(base=120, a=3, b=4):
    v = Fraction(base) * Fraction(base * a, b)
    return int(v) if v.denominator == 1 else float(v)


def check(base=120, a=3, b=4):
    h = Fraction(base * a, b)
    P = [(0, 0), (base, 0), (base + 5, h), (5, h)]
    v = abs(sum(P[i][0] * P[(i + 1) % 4][1] - P[(i + 1) % 4][0] * P[i][1] for i in range(4))) / 2
    return int(v) if v.denominator == 1 else float(v)
