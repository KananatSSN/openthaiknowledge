"""ข้อ 24 — AB : BC : CA = 4 : 3 : 5, BE ⊥ AC and DE ⊥ AB (so DE ∥ BC): AE = 16/5, CE = 9/5, BE = 12/5. Area ADE = 6·(16/25)² and
area BCE = ½·(9/5)(12/5), ratio 256/225.

The answer is the ratio. ``solve`` uses similar triangles; ``check`` builds the points and uses the shoelace formula."""

from fractions import Fraction

PARAMS = {'ab': 4, 'bc': 3}
ANSWER = 256 / 225
VARIANTS = [{'ab': 12, 'bc': 5}, {'ab': 3, 'bc': 4}, {'ab': 15, 'bc': 8}]
TOL = 1e-9


def solve(ab=4, bc=3):
    ac2 = ab * ab + bc * bc
    # ADE ~ ABC with ratio AE/AC = AB²/AC², BCE ~ ABC with ratio BC/AC
    return float(Fraction(ab ** 4, ac2 * bc * bc))


def check(ab=4, bc=3):
    import math
    B, A, C = (0.0, 0.0), (0.0, float(ab)), (float(bc), 0.0)
    ac = math.dist(A, C)
    u = ((C[0] - A[0]) / ac, (C[1] - A[1]) / ac)
    t = -(A[0] * u[0] + A[1] * u[1]) + (B[0] * u[0] + B[1] * u[1])
    E = (A[0] + t * u[0], A[1] + t * u[1])
    D = (0.0, E[1])
    area = lambda P, Q, R: abs(P[0] * (Q[1] - R[1]) + Q[0] * (R[1] - P[1]) + R[0] * (P[1] - Q[1])) / 2
    return area(A, D, E) / area(B, C, E)
