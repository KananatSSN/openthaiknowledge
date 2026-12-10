"""ข้อ 9 — diagonals 18 and 9 give 18·9/2 = 81 cm² (option 3).

The answer is the rhombus area. ``check`` uses the shoelace formula."""

from fractions import Fraction

PARAMS = {'d1': 18, 'd2': 9}
ANSWER = 81
VARIANTS = [{'d2': 12}, {'d1': 10}, {'d1': 7, 'd2': 4}]
TOL = 1e-9


def solve(d1=18, d2=9):
    v = Fraction(d1 * d2, 2)
    return int(v) if v.denominator == 1 else float(v)


def check(d1=18, d2=9):
    P = [(d1 / 2, 0), (0, d2 / 2), (-d1 / 2, 0), (0, -d2 / 2)]
    return abs(sum(P[i][0] * P[(i + 1) % 4][1] - P[(i + 1) % 4][0] * P[i][1] for i in range(4))) / 2
