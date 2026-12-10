"""ข้อ 1.28 — the right angle at A puts C directly above A at (−2, 5): area ½ × 4 × 7 = 14.

The answer is the area. ``check`` finds a from AB ⊥ AC and uses the shoelace formula."""

from fractions import Fraction

PARAMS = {'A': (-2, -2), 'B': (2, -2), 'cy': 5}
ANSWER = 14
VARIANTS = [{'cy': 8}, {'B': (6, -2)}, {'A': (-3, -2), 'cy': 1}]


def solve(A=(-2, -2), B=(2, -2), cy=5):
    v = Fraction(abs(B[0] - A[0]) * abs(cy - A[1]), 2)
    return int(v) if v.denominator == 1 else float(v)


def check(A=(-2, -2), B=(2, -2), cy=5):
    a = next(x for x in range(-100, 101) if (B[0] - A[0]) * (x - A[0]) + (B[1] - A[1]) * (cy - A[1]) == 0)
    P = [A, B, (a, cy)]
    v = Fraction(abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1]))), 2)
    return int(v) if v.denominator == 1 else float(v)
