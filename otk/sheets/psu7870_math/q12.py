"""ข้อ 12 — with a = xy, b = yz, c = zx the equations are 4a − 2b = 2, 2b − c = 2, 2c − 3a = 2: a = 2, b = 3, c = 4 and
xyz = √(abc) = 2√6.

The answer is xyz. ``k`` is the common value. ``solve`` solves the linear system; ``check`` runs Newton's method on x, y, z."""

from fractions import Fraction

PARAMS = {'k': 2}
ANSWER = 2 * 6 ** 0.5
VARIANTS = [{'k': 1}, {'k': 3}, {'k': 5}]
TOL = 1e-9


def solve(k=2):
    import math
    M = [[Fraction(4), Fraction(-2), Fraction(0)], [Fraction(0), Fraction(2), Fraction(-1)], [Fraction(-3), Fraction(0), Fraction(2)]]
    rhs = [Fraction(k)] * 3
    det = lambda m: (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
                     + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))
    D = det(M)
    vals = []
    for j in range(3):
        Mj = [row[:j] + [rhs[i]] + row[j + 1:] for i, row in enumerate(M)]
        vals.append(det(Mj) / D)
    return math.sqrt(vals[0] * vals[1] * vals[2])


def check(k=2):
    import numpy as np

    def Fn(v):
        x, y, z = v
        return np.array([y * (4 * x - 2 * z) - k, z * (2 * y - x) - k, x * (2 * z - 3 * y) - k])

    v = np.array([1.0, 1.0, 1.0])
    for _ in range(200):
        J = np.zeros((3, 3))
        for i in range(3):
            e = np.zeros(3)
            e[i] = 1e-7
            J[:, i] = (Fn(v + e) - Fn(v - e)) / 2e-7
        step = np.linalg.solve(J, -Fn(v))
        t = 1.0
        while np.any(v + t * step <= 0):
            t /= 2
        v = v + t * step
    assert np.max(np.abs(Fn(v))) < 1e-9
    return float(v[0] * v[1] * v[2])
