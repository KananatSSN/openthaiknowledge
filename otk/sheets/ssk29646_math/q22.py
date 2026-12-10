"""ข้อ 1.22 — tangent lengths are AF = s − a, BD = s − b and CE = s − c; with a < b < c this gives CE < BD < AF (option 3).

The answer is the option. ``check`` builds a scalene triangle and measures the touching points."""

from fractions import Fraction

PARAMS = {'sides': (5, 6, 7)}
ANSWER = 3
VARIANTS = [{'sides': (4, 7, 9)}, {'sides': (3, 4, 5)}, {'sides': (6, 8, 13)}]


def solve(sides=(5, 6, 7)):
    a, b, c = sides
    s = Fraction(a + b + c, 2)
    AF, BD, CE = s - a, s - b, s - c
    opts = [AF < CE < BD, AF < BD < CE, CE < BD < AF, BD < AF < CE]
    hit = [i + 1 for i, o in enumerate(opts) if o]
    return hit[0] if len(hit) == 1 else tuple(hit)


def check(sides=(5, 6, 7)):
    import math
    a, b, c = sides
    B, C = (0.0, 0.0), (float(a), 0.0)
    x = (c * c - b * b + a * a) / (2 * a)
    A = (x, math.sqrt(c * c - x * x))
    P = a + b + c
    Ic = ((a * A[0] + b * B[0] + c * C[0]) / P, (a * A[1] + b * B[1] + c * C[1]) / P)
    foot = lambda P1, P2: (lambda t: (P1[0] + t * (P2[0] - P1[0]), P1[1] + t * (P2[1] - P1[1])))(
        ((Ic[0] - P1[0]) * (P2[0] - P1[0]) + (Ic[1] - P1[1]) * (P2[1] - P1[1])) / math.dist(P1, P2) ** 2)
    D, E, Fp = foot(A, B), foot(B, C), foot(C, A)
    AF, BD, CE = math.dist(A, Fp), math.dist(B, D), math.dist(C, E)
    opts = [AF < CE < BD, AF < BD < CE, CE < BD < AF, BD < AF < CE]
    hit = [i + 1 for i, o in enumerate(opts) if o]
    return hit[0] if len(hit) == 1 else tuple(hit)
