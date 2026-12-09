"""ข้อ 19 — under z = 9 − xy, above z = 1, 0 ≤ x ≤ A, 0 ≤ y ≤ B (A = 3, B = 2): ∬(8 − xy)dA = 8AB − A²B²/4 = 48 − 9 = 39.

The answer is 39. ``check`` integrates the triple integral ∫∫∫ 1 dz dy dx by nested Gauss quadrature.
"""

from otk.sheets._shared.calculus import gauss

PARAMS = {"A": 3.0, "B": 2.0}
ANSWER = 39.0
VARIANTS = [{"A": 1.0}, {"B": 1.0}, {"A": 2.0, "B": 2.0}]
TOL = 1e-9


def solve(A=3.0, B=2.0):
    return 8 * A * B - A * A * B * B / 4


def check(A=3.0, B=2.0):
    return gauss(lambda x: gauss(lambda y: gauss(lambda z: 1.0, 1.0, 9 - x * y), 0.0, B), 0.0, A)
