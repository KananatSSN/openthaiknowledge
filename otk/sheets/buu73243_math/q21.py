"""ข้อ 18 (digest 21) — (xy² + y² − xy) + x²y y′ = 0: dividing by x²y, y′ + (1/x + 1/x²)y = 1/x is linear in y, with integrating factor
xe^{−1/x}; for the original form that is μ = xe^{−1/x}/(x²y) = e^{−1/x}/(xy) (any constant multiple works).

The answer is μ normalized to μ(1, 1) = 1, at (2, 1), (1, 2), (0.5, 3). ``check`` assumes μ = x^a y^b e^{c/x}, for which
exactness (μM)_y = (μN)_x is linear in (a, b, c) after dividing by μ: bM/y − aN/x + cN/x² = N_x − M_y; it solves that at
sample points by least squares, with M_y and N_x by numeric differences.
"""

import math

import numpy as np

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"k": 1.0}
PTS = ((2.0, 1.0), (1.0, 2.0), (0.5, 3.0))
VARIANTS = [{"k": 0.0}, {"k": 2.0}, {"k": -1.0}]
TOL = 1e-6


def solve(k=1.0):
    """With M = kxy² + y² − xy: y′ + (k/x + 1/x²)y = 1/x, so μ = x^k e^{−1/x}/(x²y) = x^{k−2}e^{−1/x}/y."""
    def mu(x, y):
        return x ** (k - 2) * math.exp(-1 / x) / y

    return tuple(mu(x, y) / mu(1.0, 1.0) for x, y in PTS)


def check(k=1.0):
    def M(x, y):
        return k * x * y * y + y * y - x * y

    def N(x, y):
        return x * x * y

    rows, rhs = [], []
    for x, y in ((0.7, 1.3), (1.5, 0.6), (2.2, 2.0), (0.9, 0.4), (3.0, 1.1)):
        rows.append([-N(x, y) / x, M(x, y) / y, N(x, y) / x ** 2])
        rhs.append(deriv(lambda s: N(s, y), x) - deriv(lambda s: M(x, s), y))
    a, b, c = np.linalg.lstsq(np.array(rows), np.array(rhs), rcond=None)[0]

    def mu(x, y):
        return x ** a * y ** b * math.exp(c / x)

    return tuple(float(mu(x, y) / mu(1.0, 1.0)) for x, y in PTS)


ANSWER = solve()
