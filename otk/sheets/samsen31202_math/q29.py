"""ข้อ 29 — right angles at A and B make AD ∥ BC: BCD = ½·17·20 = 170 and ABD = ½·13·20 = 130, 40 apart.

The answer is the difference. ``check`` uses the shoelace formula."""

from fractions import Fraction

PARAMS = {'ad': 13, 'ab': 20, 'bc': 17}
ANSWER = 40
VARIANTS = [{'bc': 25}, {'ab': 30}, {'ad': 20, 'bc': 11}]


def solve(ad=13, ab=20, bc=17):
    v = Fraction(abs(bc - ad) * ab, 2)
    return int(v) if v.denominator == 1 else float(v)


def check(ad=13, ab=20, bc=17):
    A, B = (0, ab), (0, 0)
    C, D = (bc, 0), (ad, ab)
    area = lambda P, Q, R: Fraction(abs(P[0] * (Q[1] - R[1]) + Q[0] * (R[1] - P[1]) + R[0] * (P[1] - Q[1])), 2)
    v = abs(area(B, C, D) - area(A, B, D))
    return int(v) if v.denominator == 1 else float(v)
