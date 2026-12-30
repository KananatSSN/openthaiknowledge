"""ข้อ 28 — With AB = 7: EF = 4 and DG = 1.

``check`` uses coordinates; s is the 225."""
from fractions import Fraction

PARAMS = {'s': 225}
ANSWER = 45
VARIANTS = [{'s': 180}]


def solve(s=225):
    return Fraction(s, 5)


def check(s=225):
    # places on AB, AC and BC measured from A, A and B
    d = Fraction(3, 7)
    f = d                                    # EF is parallel to AB, so BF : BC = AE : AC = d
    g = 1 - f                                # FG is parallel to CA, so BG : BA = f
    ef, dg = 1 - d, g - d
    return s * dg / (ef + dg)

