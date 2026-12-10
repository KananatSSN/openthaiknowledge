"""ข้อ 8 — A₁ + A₂ for 1/((x − s)² − a²) (a = 2, s = 0): residues 1/(2a) and −1/(2a), sum 0 (the numerator has degree
two less than the denominator). With a numerator mx + 1 the sum is m. ``check`` solves for A₁, A₂ from two values.
"""

import numpy as np

PARAMS = {"a": 2.0, "m": 0.0}
ANSWER = 0.0
VARIANTS = [{"a": 3.0}, {"m": 1.0}, {"a": 0.5, "m": -2.0}]
TOL = 1e-9


def solve(a=2.0, m=0.0):
    a1 = (m * a + 1) / (2 * a)
    a2 = (-m * a + 1) / (-2 * a)
    return a1 + a2


def check(a=2.0, m=0.0):
    xs = [a + 1.7, -a - 0.6]
    rows = [[1 / (x - a), 1 / (x + a)] for x in xs]
    rhs = [(m * x + 1) / (x * x - a * a) for x in xs]
    return float(sum(np.linalg.solve(np.array(rows), np.array(rhs))))
