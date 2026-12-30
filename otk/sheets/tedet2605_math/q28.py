"""ข้อ 28 — AP/AD = 3/4 and AQ/AE = 3/5 of the triangle ADE with 60: 27.

``check`` intersects the lines with coordinates; s is the 60."""
from fractions import Fraction

PARAMS = {'s': 60}
ANSWER = 27
VARIANTS = [{'s': 80}]


def solve(s=60):
    return Fraction(s * 3 * 3, 4 * 5)


def check(s=60):
    # B = (0, 0), C = (3, 0), A = (0, 3), M = (3/2, 3/2); BM is the line y = x
    def cut(e):                              # from (0, 3) to (e, 0)
        t = Fraction(3, 3 + e)
        return (t * e, 3 - 3 * t)
    p, r = cut(1), cut(2)
    area = abs(p[0] * (r[1] - 3) - r[0] * (p[1] - 3)) / 2
    return area * s / Fraction(3, 2)

