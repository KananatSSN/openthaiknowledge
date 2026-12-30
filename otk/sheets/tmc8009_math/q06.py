"""ข้อ 6 — The diagonal AC cuts it into triangles of 6 and 24, together 30 (C is a re-entrant corner).

``check`` uses the formula with coordinates; c is the point C."""
from fractions import Fraction

PARAMS = {'c': (6, 6)}
ANSWER = 30
VARIANTS = [{'c': (9, 9)}]


def solve(c=(6, 6)):
    def tri(p, q):
        return Fraction(abs(p[0] * q[1] - p[1] * q[0]), 2)
    return tri((10, 8), c) + tri(c, (4, 12))


def check(c=(6, 6)):
    pts = [(0, 0), (10, 8), c, (4, 12)]
    return Fraction(abs(sum((p[0] - q[0]) * (p[1] + q[1]) for p, q in zip(pts, pts[1:] + pts[:1]))), 2)

