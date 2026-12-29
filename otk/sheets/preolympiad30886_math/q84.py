"""ข้อ 84 — Triangles ACD and ABC share A and have equal marked angles, so CD = 15·15/25 = 9.

``check`` places D on AB from AD = AC²/AB and measures CD."""
import math
from fractions import Fraction

PARAMS = {'ac': 15, 'bc': 15, 'ab': 25}
ANSWER = 9
VARIANTS = [{'ab': 20}, {'ac': 12, 'bc': 10, 'ab': 16}, {'ac': 8, 'bc': 14, 'ab': 18}]


def solve(ac=15, bc=15, ab=25):
    return Fraction(ac * bc, ab)


def check(ac=15, bc=15, ab=25):
    x = (ac * ac + ab * ab - bc * bc) / (2 * ab)
    C, D = (x, math.sqrt(ac * ac - x * x)), (ac * ac / ab, 0.0)
    b = math.atan2(C[1], ab - C[0])
    u, v = (-C[0], -C[1]), (D[0] - C[0], -C[1])
    acd = math.acos((u[0] * v[0] + u[1] * v[1]) / math.hypot(*u) / math.hypot(*v))
    assert math.isclose(b, acd)
    return math.dist(C, D)
