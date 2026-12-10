"""ข้อ 2 — legs of 18 give 18·18/2 = 162 cm² (option 4).

The answer is the area. ``check`` uses the shoelace formula."""

from fractions import Fraction

PARAMS = {'a': 18}
ANSWER = 162
VARIANTS = [{'a': 10}, {'a': 7}, {'a': 30}]
TOL = 1e-9


def solve(a=18):
    v = Fraction(a * a, 2)
    return int(v) if v.denominator == 1 else float(v)


def check(a=18):
    P = [(0, 0), (a, 0), (0, a)]
    return abs(sum(P[i][0] * P[(i + 1) % 3][1] - P[(i + 1) % 3][0] * P[i][1] for i in range(3))) / 2
