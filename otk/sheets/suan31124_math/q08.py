"""ข้อ 8 — DG ∥ AB makes DGC similar to ABC with ratio 1/3, and DEF is DGC scaled by 2: ABC : DEF = 3² : 2² = 9 : 4.

The answer is the ratio. The figure is read as the transcript describes it. ``check`` builds the triangles in coordinates."""

from fractions import Fraction

PARAMS = {'bc': 3, 'de': 2}
ANSWER = (9, 4)
VARIANTS = [{'bc': 4}, {'de': 3}, {'bc': 5, 'de': 2}]


def solve(bc=3, de=2):
    q = Fraction(bc * bc, de * de)
    return (q.numerator, q.denominator)


def check(bc=3, de=2):
    shoe = lambda P: abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1]))) / 2
    A, B, C = (0.0, 0.0), (2.0, 6.0), (9.0, 0.0)
    G = (C[0] + (B[0] - C[0]) / bc, C[1] + (B[1] - C[1]) / bc)       # CG = BC/bc
    D = (G[0] - (B[0] - A[0]) * G[1] / B[1], 0.0)                      # DG ∥ AB
    E = (D[0] + de * (G[0] - D[0]), de * G[1])
    Fp = (E[0] + (C[0] - B[0]) * E[1] / (B[1] - C[1]), 0.0)          # EF ∥ BC
    q = Fraction(shoe([A, B, C]) / shoe([D, E, Fp])).limit_denominator(1000)
    return (q.numerator, q.denominator)
