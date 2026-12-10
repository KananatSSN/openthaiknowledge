"""ข้อ 2.7 — the shaded region is the half circle on AC (481.25) plus the triangle (294) less the quarter circle of radius 21 at B
(346.5): 428.75, and 80% is 343.

The answer is 80% of the shaded area with π = 22/7. ``check`` first confirms on a grid that the quarter circle lies inside the half
circle and triangle together, then adds the pieces."""

from fractions import Fraction

PARAMS = {'bc': 21, 'ab': 28, 'pct': 80}
ANSWER = 343
VARIANTS = [{'pct': 40}, {'bc': 15, 'ab': 20}, {'bc': 9, 'ab': 12, 'pct': 20}]


def solve(bc=21, ab=28, pct=80):
    ac2 = bc * bc + ab * ab
    v = Fraction(pct, 100) * (Fraction(22, 7) * Fraction(ac2, 4) / 2 + Fraction(ab * bc, 2) - Fraction(22, 7) * bc * bc / 4)
    return int(v) if v.denominator == 1 else float(v)


def check(bc=21, ab=28, pct=80):
    import math
    A, C = (0.0, float(ab)), (float(bc), 0.0)
    M = (C[0] / 2, A[1] / 2)
    R = math.dist(A, C) / 2
    in_tri = lambda x, y: x >= 0 and y >= 0 and x / bc + y / ab <= 1 + 1e-12
    in_half = lambda x, y: math.dist((x, y), M) <= R + 1e-9 and x / bc + y / ab >= 1 - 1e-12
    for i in range(0, 201):
        for j in range(0, 201):
            x, y = bc * i / 200, bc * j / 200
            if x * x + y * y <= bc * bc:
                assert in_tri(x, y) or in_half(x, y)
    tri = ab * bc / 2
    v = pct / 100 * (22 / 7 * R * R / 2 + tri - 22 / 7 * bc * bc / 4)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
