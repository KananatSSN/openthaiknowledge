"""ข้อ 15 — A(−2, 0), B(0, 8) give slope 4; through the centre (35, −5) the line meets the X axis at 145/4.

The circle is x² + y² + Dx + Ey + F = 0; the answer is the x-coordinate.
``check`` finds A and B by bisection."""
import math
from fractions import Fraction

PARAMS = {'D': -70, 'E': 10, 'F': -144}
ANSWER = Fraction(145, 4)
VARIANTS = [{'D': -10}, {'E': -6, 'F': -40}, {'D': -4, 'E': 2, 'F': -20}]


def solve(D=-70, E=10, F=-144):
    a = (-D - math.sqrt(D * D - 4 * F)) / 2
    b = (-E + math.sqrt(E * E - 4 * F)) / 2
    return -D / 2 - (-E / 2) / (b / -a)


def check(D=-70, E=10, F=-144):
    def edge(k, sign):                           # from the origin (inside) out along an axis
        lo, hi = 0.0, 1000.0
        for _ in range(100):
            t = (lo + hi) / 2
            lo, hi = (t, hi) if t * t + k * sign * t + F < 0 else (lo, t)
        return sign * (lo + hi) / 2

    a, b = edge(D, -1), edge(E, 1)
    # direction (−a, b) from the centre (h, k): k + tb = 0
    t = (E / 2) / b
    return -D / 2 - a * t
