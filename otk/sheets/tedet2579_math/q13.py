"""ข้อ 13 — 8 edges are skew to AB, 4 faces are parallel to BH and 2 are perpendicular to CI.

``check`` computes with vectors for a prism over a regular polygon; n is the 6 corners of the base."""
from math import cos, pi, sin

PARAMS = {'n': 6}
ANSWER = 14
VARIANTS = [{'n': 8}]


def solve(n=6):
    return (n - 2) + (n - 2) + (n - 2) + 2


def check(n=6):
    c = [(round(cos(2 * pi * k / n), 9), round(sin(2 * pi * k / n), 9)) for k in range(n)]
    base = [(c[k], c[(k + 1) % n]) for k in range(n)]
    A, B = base[0]

    def cross(p, r):
        return p[0] * r[1] - p[1] * r[0]
    ab = (B[0] - A[0], B[1] - A[1])
    par = sum(abs(cross(ab, (r[0] - p[0], r[1] - p[1]))) < 1e-7 for p, r in base)
    low = n - par                                # lower edges that are not parallel to AB; the upper ones all cross it
    up = sum(abs(cross(ab, (p[0] - A[0], p[1] - A[1]))) > 1e-7 for p in c)
    side = sum(B not in e for e in base)         # side faces away from the edge BH
    return low + up + side + 2

