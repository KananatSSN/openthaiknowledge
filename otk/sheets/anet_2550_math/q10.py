"""ข้อ 10 — a² + b² = 5 and 2a² − 3b² = √(4a² + 9b²) give a = 2, b = 1: (2, 1, 2) × (4, −3, 0) = (6, 8, −10).

``n`` and ``cos2`` are |u|² and cos² θ, with cos θ > 0. ``solve`` uses the quadratic for a²; ``check`` tries whole a and b."""
import math
from fractions import Fraction

PARAMS = {'n': 9, 'cos2': Fraction(1, 9)}
ANSWER = (6, 8, -10)
VARIANTS = [{'n': 14, 'cos2': Fraction(5, 14)}, {'n': 17, 'cos2': Fraction(1, 34)}, {'n': 21, 'cos2': Fraction(841, 1533)}]


def cross(a, b):
    return 6 * b, 4 * a, -5 * a * b


def solve(n, cos2):
    # with A = a² and b² = m − A: (5A − 3m)² = cos²θ·n·(9m − 5A)
    m = n - 4
    k = cos2 * n
    p, q, r = 25, 5 * k - 30 * m, 9 * m * m - 9 * k * m
    A = (-q + math.sqrt(q * q - 4 * p * r)) / (2 * p)
    return cross(round(math.sqrt(A)), round(math.sqrt(m - A)))


def check(n, cos2):
    out = []
    for a in range(1, 20):
        for b in range(1, 20):
            dot = 2 * a * a - 3 * b * b
            if a * a + b * b + 4 == n and dot > 0 and dot ** 2 == cos2 * n * (4 * a * a + 9 * b * b):
                u, v = (a, b, 2), (2 * a, -3 * b, 0)
                out.append((u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]))
    return out[0] if len(out) == 1 else None
