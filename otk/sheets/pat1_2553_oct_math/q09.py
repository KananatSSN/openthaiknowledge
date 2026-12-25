"""ข้อ 9 — the shoelace sum is −22 − 24 − 12 − 6 = −64, so the area is 32.

``A`` is the first corner. ``check`` cuts along AC and uses Heron's rule."""
import math
from fractions import Fraction

PARAMS = {'A': (-2, 3)}
ANSWER = 32
VARIANTS = [{'A': (-4, 3)}, {'A': (-2, 5)}, {'A': (0, 1)}]
REST = ((2, 8), (4, 4), (0, -3))


def solve(A):
    P = (A,) + REST
    return Fraction(abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1]))), 2)


def check(A):
    def heron(P, Q, R):
        a, b, c = math.dist(Q, R), math.dist(P, R), math.dist(P, Q)
        s = (a + b + c) / 2
        return math.sqrt(s * (s - a) * (s - b) * (s - c))
    return heron(A, REST[0], REST[1]) + heron(A, REST[1], REST[2])
