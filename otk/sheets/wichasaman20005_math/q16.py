"""ข้อ 16 — B + C = arccos(−1/15) gives cos A = 1/15, so BC² = 3² + 5² − 2·3·5·(1/15) = 32 and BC = 4√2.

AB = c, AC = b, cos(B + C) = r. ``check`` places the triangle in coordinates, confirms B + C from the angles at B and
C, and measures BC."""
import math
from fractions import Fraction

PARAMS = {'c': 3, 'b': 5, 'r': Fraction(-1, 15)}
ANSWER = 4 * math.sqrt(2)
TOL = 1e-9
VARIANTS = [{'c': 4, 'b': 6, 'r': Fraction(-1, 8)}, {'c': 5, 'b': 5, 'r': Fraction(1, 2)},
            {'c': 2, 'b': 7, 'r': Fraction(-1, 7)}]


def solve(c=3, b=5, r=Fraction(-1, 15)):
    return math.sqrt(b * b + c * c + 2 * b * c * r)


def check(c=3, b=5, r=Fraction(-1, 15)):
    A = math.pi - math.acos(r)
    PA, PB, PC = (0.0, 0.0), (float(c), 0.0), (b * math.cos(A), b * math.sin(A))

    def ang(P, Q, R):
        u = (Q[0] - P[0], Q[1] - P[1])
        v = (R[0] - P[0], R[1] - P[1])
        return math.acos((u[0] * v[0] + u[1] * v[1]) / (math.hypot(*u) * math.hypot(*v)))
    assert abs(math.cos(ang(PB, PA, PC) + ang(PC, PA, PB)) - r) < 1e-12
    return math.dist(PB, PC)
