"""ข้อ 9 — diagonals 9.2 and 13.5 cm give 62.1 cm² (option 1).

The answer is d1 × d2 ÷ 2. ``check`` applies the shoelace formula to the rhombus with those diagonals."""

from fractions import Fraction

PARAMS = {'d1': 9.2, 'd2': 13.5, 'k': 1}
ANSWER = 62.1
VARIANTS = [{'d1': 8}, {'d2': 12.5}, {'d1': 6.4, 'd2': 7.5}]


def solve(d1=9.2, d2=13.5, k=1):
    v = Fraction(str(d1)) * Fraction(str(d2)) / 2 * k
    return int(v) if v.denominator == 1 else float(v)


def check(d1=9.2, d2=13.5, k=1):
    p, q = Fraction(str(d1)) / 2, Fraction(str(d2)) / 2
    P = [(p, 0), (0, q), (-p, 0), (0, -q)]
    v = abs(sum(P[i][0] * P[(i + 1) % 4][1] - P[(i + 1) % 4][0] * P[i][1] for i in range(4))) / 2 * k
    return int(v) if v.denominator == 1 else float(v)
