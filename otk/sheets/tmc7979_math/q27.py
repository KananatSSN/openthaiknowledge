"""ข้อ 27 — AC = 51 and CE = AF = (45 + 24 + 51)/2 − 45 = 15, so EF = 51 − 30 = 21.

``check`` finds the points of contact with coordinates; ab and bc are the sides."""
from math import hypot, isqrt

PARAMS = {'ab': 45, 'bc': 24}
ANSWER = 21
TOL = 1e-6
VARIANTS = [{'ab': 12, 'bc': 5}]


def solve(ab=45, bc=24):
    return abs(ab - bc)


def check(ab=45, bc=24):
    # A(0, 0), B(ab, 0), C(ab, bc); the circle of ABC touches AB and BC
    ac = isqrt(ab * ab + bc * bc)
    r = ab * bc / (ab + bc + ac)
    def foot(x, y):
        t = (x * ab + y * bc) / ac ** 2
        return t * ab, t * bc
    e, f = foot(ab - r, r), foot(r, bc - r)
    return hypot(e[0] - f[0], e[1] - f[1])

