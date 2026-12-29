"""ข้อ 17 — Triangles OEB and OAD are similar in ratio 1 : 4, so m = 4/5, n = 1/5 and m + n = 1.

``check`` intersects the lines in coordinates and returns m + w·n (w = 1 in the question)."""
from fractions import Fraction

PARAMS = {'w': 1}
ANSWER = 1
VARIANTS = [{'w': 2}]


def solve(w=1):
    return Fraction(4, 5) + w * Fraction(1, 5)


def check(w=1):
    A, B, D = (0, 0), (5, 0), (2, 4)
    E = (B[0] + Fraction(2, 4), B[1] + Fraction(4, 4))
    # m·E = B + n(D − B)
    dx, dy = D[0] - B[0], D[1] - B[1]
    n = Fraction(B[1] * E[0] - B[0] * E[1]) / (dx * E[1] - dy * E[0])
    m = (B[0] + n * dx) / E[0]
    assert m * E[1] == B[1] + n * dy and A == (0, 0)
    return m + w * n
