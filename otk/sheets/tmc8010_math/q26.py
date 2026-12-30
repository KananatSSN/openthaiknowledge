"""ข้อ 26 — With A = (0, 0), B = (4, 0), D = (0, 1): P = (4/3, 2/3) and Q = (6/5, 3/5), so the area is 1/15 and 1 + 225 = 226.

``check`` finds the points with fractions; g is AG."""
from fractions import Fraction

PARAMS = {'g': 3}
ANSWER = 226
VARIANTS = [{'g': 2}]


def solve(g=3):
    # x/2 + x/g = 1 on DG, x/2 + x/4 = 1 on DB; the area is (difference of x) · 1/2 · (DA = 1)
    d = (Fraction(4, 3) - Fraction(2 * g, g + 2)) / 2
    return d.numerator ** 2 + d.denominator ** 2


def check(g=3):
    def meet(p, q, r, s):                                   # lines pq and rs
        d = (p[0] - q[0]) * (r[1] - s[1]) - (p[1] - q[1]) * (r[0] - s[0])
        u, v = p[0] * q[1] - p[1] * q[0], r[0] * s[1] - r[1] * s[0]
        return Fraction(u * (r[0] - s[0]) - (p[0] - q[0]) * v, d), Fraction(u * (r[1] - s[1]) - (p[1] - q[1]) * v, d)
    P, Q, D = meet((0, 0), (2, 1), (4, 0), (0, 1)), meet((0, 0), (2, 1), (0, 1), (g, 0)), (0, 1)
    area = abs((P[0] - D[0]) * (Q[1] - D[1]) - (P[1] - D[1]) * (Q[0] - D[0])) / 2
    return area.numerator ** 2 + area.denominator ** 2
