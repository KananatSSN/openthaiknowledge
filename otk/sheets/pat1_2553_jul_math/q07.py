"""ข้อ 7 — (cos A)/a = (b² + c² − a²)/(2abc), and the three add to (a² + b² + c²)/(2abc): choice 1.

``sides`` are any triangle. The answer lists the choices that agree. ``check`` measures the angles."""
import math
from fractions import Fraction

PARAMS = {'sides': (4, 5, 6)}
ANSWER = (1,)
VARIANTS = [{'sides': (3, 4, 5)}, {'sides': (2, 2, 3)}, {'sides': (7, 11, 6)}]


def pick(sides, value):
    a, b, c = sides
    s, p = a * a + b * b + c * c, a * b * c
    rows = (s / (2 * p), (a + b + c) ** 2 / p, (a + b + c) ** 2 / (2 * p), s / p)
    return tuple(i for i, v in enumerate(rows, 1) if abs(v - value) < 1e-9)


def solve(sides):
    a, b, c = sides
    return pick(sides, float(sum(Fraction(y * y + z * z - x * x, 2 * a * b * c) for x, y, z in ((a, b, c), (b, c, a), (c, a, b)))))


def check(sides):
    a, b, c = sides
    B, C = (0.0, 0.0), (float(a), 0.0)
    x = (a * a + c * c - b * b) / (2 * a)
    A = (x, math.sqrt(c * c - x * x))

    def cos(P, Q, R):                                     # at P
        u, v = (Q[0] - P[0], Q[1] - P[1]), (R[0] - P[0], R[1] - P[1])
        return (u[0] * v[0] + u[1] * v[1]) / math.hypot(*u) / math.hypot(*v)
    return pick(sides, cos(A, B, C) / a + cos(B, A, C) / b + cos(C, A, B) / c)
