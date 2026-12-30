"""ข้อ 25 — DBEG is 13/64 of the triangle and GEC is 30/64 of it.

``check`` uses coordinates; s is the 26."""
from fractions import Fraction

PARAMS = {'s': 26}
ANSWER = 60
VARIANTS = [{'s': 39}]


def solve(s=26):
    # G is at 13/64 + 27/64 of the height of A
    h = Fraction(1, 4) * Fraction(1, 4) + Fraction(3, 4) * Fraction(3, 4)
    gec = Fraction(3, 4) * h
    adf = Fraction(3, 16)
    gfc = Fraction(1, 4) * (Fraction(3, 4) * Fraction(3, 4))
    return s * gec / (1 - adf - gfc - gec)


def check(s=26):
    A, B, C = (Fraction(1), Fraction(4)), (Fraction(0), Fraction(0)), (Fraction(5), Fraction(0))

    def cut(P, R, t):
        return tuple(p + t * (r - p) for p, r in zip(P, R))

    def area(*p):
        return abs(sum(a[0] * b[1] - a[1] * b[0] for a, b in zip(p, p[1:] + p[:1]))) / 2
    D, E, F = cut(A, B, Fraction(3, 4)), cut(B, C, Fraction(1, 4)), cut(C, A, Fraction(3, 4))
    G = cut(D, F, Fraction(3, 4))
    return s * area(G, E, C) / area(D, B, E, G)

