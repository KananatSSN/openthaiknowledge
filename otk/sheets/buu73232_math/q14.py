"""ข้อ 14 — (x³ + 2x² + x + d)/(x²(x² + 1)) (d = 1) = A/x + B/x² + (Cx + D)/(x² + 1): clearing denominators,
A x(x² + 1) + B(x² + 1) + (Cx + D)x² = x³ + 2x² + x + d gives B = d, A = 1, C = 0, D = 2 − d: 1/x + 1/x² + 1/(x² + 1).

The answer is (A, B, C, D). ``solve`` matches coefficients; ``check`` fits the four fractions to sampled values (numpy).
"""

import numpy as np

PARAMS = {"d": 1.0}
ANSWER = (1.0, 1.0, 0.0, 1.0)
VARIANTS = [{"d": 0.0}, {"d": 2.0}, {"d": -3.0}]
TOL = 1e-8


def solve(d=1.0):
    B = d                 # x⁰
    A = 1.0               # x¹: A = 1
    C = 1.0 - A           # x³: A + C = 1
    D = 2.0 - B           # x²: B + D = 2
    return (A, B, C, D)


def check(d=1.0):
    xs = np.array([0.5, 0.8, 1.3, 2.0, 2.7, -1.1, -2.4])
    target = (xs ** 3 + 2 * xs ** 2 + xs + d) / (xs ** 2 * (xs ** 2 + 1))
    M = np.column_stack([1 / xs, 1 / xs ** 2, xs / (xs ** 2 + 1), 1 / (xs ** 2 + 1)])
    return tuple(float(v) for v in np.linalg.lstsq(M, target, rcond=None)[0])
