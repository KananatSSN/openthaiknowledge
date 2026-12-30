"""ข้อ 30 — PR is 2/3 of the width, and Q stands 1/3 of the height above it: 1/9 of 108.

``check`` uses coordinates for several E; s is the 108."""
from fractions import Fraction

PARAMS = {'s': 108}
ANSWER = 12
VARIANTS = [{'s': 72}]


def solve(s=108):
    return Fraction(s, 9)


def check(s=108):
    out = set()
    for k in range(1, 6):
        A, B, C, D, E = (0, 6), (0, 0), (6, 0), (6, 6), (k, 0)
        P, R, Q = ((sum(p[0] for p in t), sum(p[1] for p in t)) for t in ((A, B, E), (D, E, C), (A, E, D)))
        out.add(Fraction(abs((R[0] - P[0]) * (Q[1] - P[1]) - (Q[0] - P[0]) * (R[1] - P[1])), 18) * s / 36)
    return out.pop() if len(out) == 1 else None
