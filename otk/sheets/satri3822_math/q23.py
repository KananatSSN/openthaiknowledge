"""ข้อ 23 — BE : AE = 1 : 2 puts AE at 2/3 of AB, so ADE is ½ · ⅔ of the parallelogram: ABCD is 3 times ADE.

The answer is the ratio. ``check`` uses the shoelace formula on a slanted parallelogram."""

from fractions import Fraction

PARAMS = {'r': (1, 2)}
ANSWER = 3
VARIANTS = [{'r': (1, 1)}, {'r': (1, 5)}, {'r': (2, 1)}]


def solve(r=(1, 2)):
    ae = Fraction(r[1], r[0] + r[1])
    v = 1 / (ae / 2)
    return int(v) if v.denominator == 1 else float(v)


def check(r=(1, 2)):
    shoe = lambda P: abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1]))) / 2
    A, B, C, D = (0.0, 0.0), (9.0, 0.0), (12.0, 5.0), (3.0, 5.0)
    t = r[1] / (r[0] + r[1])
    E = (A[0] + t * (B[0] - A[0]), 0.0)
    v = shoe([A, B, C, D]) / shoe([A, D, E])
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
