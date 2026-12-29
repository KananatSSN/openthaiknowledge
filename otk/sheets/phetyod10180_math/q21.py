"""ข้อ 21 — AF and HC have slope 2/3 and are 1/√13 apart; so are DE and GB: area 1/13.

``check`` intersects the lines and uses coordinates; k is the ratio 2 : 1."""
from fractions import Fraction

PARAMS = {'k': 2}
ANSWER = 1 / 13
VARIANTS = [{'k': 1}]


def solve(k=2):
    t = Fraction(1, k + 1)
    return float(t * t / (1 + (1 - t) ** 2))


def check(k=2):
    s = Fraction(k, k + 1)
    A, B, C, D = (0, 0), (1, 0), (1, 1), (0, 1)
    E, F, G, H = (s, 0), (1, s), (1 - s, 1), (0, 1 - s)

    def meet(p, q, r, t):
        a, b, c, d = q[0] - p[0], q[1] - p[1], t[0] - r[0], t[1] - r[1]
        u = Fraction((r[0] - p[0]) * d - (r[1] - p[1]) * c) / (a * d - b * c)
        return p[0] + u * a, p[1] + u * b
    pts = [meet(D, E, A, F), meet(A, F, G, B), meet(G, B, H, C), meet(H, C, D, E)]
    return float(abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(pts, pts[1:] + pts[:1]))) / 2)
