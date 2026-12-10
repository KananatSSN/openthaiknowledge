"""ข้อ 5 — legs 10 and 13 give 10·13/2 = 65 m² (option 4).

The answer is the area. ``check`` uses the shoelace formula."""

from fractions import Fraction

PARAMS = {'a': 10, 'b': 13}
ANSWER = 65
VARIANTS = [{'b': 9}, {'a': 14}, {'a': 7, 'b': 11}]
TOL = 1e-9


def solve(a=10, b=13):
    v = Fraction(a * b, 2)
    return int(v) if v.denominator == 1 else float(v)


def check(a=10, b=13):
    P = [(0, 0), (a, 0), (0, b)]
    return abs(sum(P[i][0] * P[(i + 1) % 3][1] - P[(i + 1) % 3][0] * P[i][1] for i in range(3))) / 2
