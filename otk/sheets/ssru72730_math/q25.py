"""ข้อ 8.2 (digest 25) — the line where x − 2y + 3z = 5 and 5x + y − z = 7 meet: direction n₁ × n₂ = ⟨−1, 16, 11⟩, and at z = 0,
x = 19/11, y = −18/11: (x − 19/11)/(−1) = (y + 18/11)/16 = z/11.

The answer is (point at z = 0, direction scaled to z-component 11). ``check`` solves the two planes at z = 0 and z = 11 (numpy)
and differences the points.
"""

import numpy as np

PARAMS = {"d": (5.0, 7.0)}
ANSWER = ((19 / 11, -18 / 11, 0.0), (-1.0, 16.0, 11.0))
VARIANTS = [{"d": (0.0, 0.0)}, {"d": (1.0, -2.0)}, {"d": (11.0, 22.0)}]
TOL = 1e-9


def solve(d=(5.0, 7.0)):
    n1, n2 = (1.0, -2.0, 3.0), (5.0, 1.0, -1.0)
    direction = (n1[1] * n2[2] - n1[2] * n2[1], n1[2] * n2[0] - n1[0] * n2[2], n1[0] * n2[1] - n1[1] * n2[0])
    det = n1[0] * n2[1] - n1[1] * n2[0]                      # z = 0: x − 2y = d₁, 5x + y = d₂ by Cramer
    x = (d[0] * n2[1] - n1[1] * d[1]) / det
    y = (n1[0] * d[1] - d[0] * n2[0]) / det
    return ((x, y, 0.0), direction)


def check(d=(5.0, 7.0)):
    M = np.array([[1.0, -2.0], [5.0, 1.0]])

    def at(z):
        x, y = np.linalg.solve(M, np.array([d[0] - 3 * z, d[1] + z]))
        return np.array([x, y, z])

    p, q = at(0.0), at(11.0)
    return (tuple(float(v) for v in p), tuple(float(v) for v in q - p))
