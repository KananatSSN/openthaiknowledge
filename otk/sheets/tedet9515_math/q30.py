"""ข้อ 30 — GJ = JK = 4: AGK is 8 times ILF, and JLK is as large as ILF.

``check`` uses coordinates; w is the number of triangles as large as ILF."""
from fractions import Fraction

PARAMS = {'w': 1}
ANSWER = 7
VARIANTS = [{'w': 2}]


def solve(w=1):
    return Fraction(8 - 1, w)


def check(w=1):
    def cross(p, r, s, t):
        a, b, c, d = r[0] - p[0], r[1] - p[1], t[0] - s[0], t[1] - s[1]
        m = ((s[0] - p[0]) * d - (s[1] - p[1]) * c) / (a * d - b * c)
        return (p[0] + m * a, p[1] + m * b)

    def area(*p):
        return abs(sum(a[0] * b[1] - a[1] * b[0] for a, b in zip(p, p[1:] + p[:1]))) / 2
    out = set()
    for a in (Fraction(2), Fraction(5)):
        A, B, C = (a, Fraction(3)), (Fraction(0), Fraction(0)), (Fraction(12), Fraction(0))
        F = (2 * (a + 12) / 3, Fraction(2))
        G, E = (a / 3, Fraction(1)), (2 * a / 3, Fraction(2))
        J, K = cross(B, F, G, (9, 1)), cross(A, C, G, (9, 1))
        L, I_ = cross(A, C, B, F), cross(A, C, E, F)
        assert K[0] - J[0] == 4 and L == ((F[0] + J[0]) / 2, (F[1] + J[1]) / 2)
        out.add(area(A, G, J, L) / (w * area(I_, L, F)))
    return out.pop() if len(out) == 1 else None
