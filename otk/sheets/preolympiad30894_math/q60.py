"""ข้อ 60 — Triangles CED and CBA share C and have right angles, so DE/CD = AB/AC (= sin C).

Legs ab and bc, with D at fraction ``t`` of CB from C. The answer lists the true ratios.
``check`` drops the perpendicular with coordinates."""
import math

PARAMS = {'ab': 5, 'bc': 4, 't': 0.6}
ANSWER = 'ก'
VARIANTS = [{'ab': 7}, {'bc': 9, 't': 0.3}, {'ab': 3, 'bc': 8}]


def solve(ab=5, bc=4, t=0.6):
    ac = math.hypot(ab, bc)
    de_cd = math.sin(math.atan2(ab, bc))
    ratios = {'ก': ab / ac, 'ข': ab / bc, 'ค': bc / ac, 'ง': ac / bc}
    return ', '.join(k for k, r in ratios.items() if math.isclose(r, de_cd))


def check(ab=5, bc=4, t=0.6):
    A, C, D = (0.0, float(ab)), (float(bc), 0.0), (bc * (1 - t), 0.0)
    u = (A[0] - C[0], A[1] - C[1])
    s = ((D[0] - C[0]) * u[0] + (D[1] - C[1]) * u[1]) / (u[0] ** 2 + u[1] ** 2)
    E = (C[0] + s * u[0], C[1] + s * u[1])
    r, ac = math.dist(D, E) / math.dist(C, D), math.dist(A, C)
    return ', '.join(k for k, v in zip('กขคง', (ab / ac, ab / bc, bc / ac, ac / bc)) if math.isclose(v, r))
