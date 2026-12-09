"""ข้อ 36 — u_xyz = 3x² + 2y − 3z²: integrating in z, y and x gives the particular part x³yz + xy²z − xyz³, plus f(x, y) + g(y, z) + h(x, z).

The answer is the coefficients of (x³yz, xy²z, xyz³) in the particular part. ``check`` integrates the right side three times
by Gauss quadrature at sample points and fits the monomials by least squares.
"""

import numpy as np

from otk.sheets._shared.calculus import gauss

PARAMS = {"c": (3.0, 2.0, -3.0)}
ANSWER = (1.0, 1.0, -1.0)
VARIANTS = [{"c": (1.0, 0.0, 0.0)}, {"c": (0.0, 4.0, 6.0)}, {"c": (-6.0, 1.0, 3.0)}]
TOL = 1e-8


def solve(c=(3.0, 2.0, -3.0)):
    return (c[0] / 3, c[1] / 2, c[2] / 3)


def check(c=(3.0, 2.0, -3.0)):
    def rhs(x, y, z):
        return c[0] * x * x + c[1] * y + c[2] * z * z

    pts = [(0.5 + 0.3 * i, 0.4 + 0.5 * j, 0.7 + 0.2 * k) for i in range(2) for j in range(2) for k in range(2)]
    vals = [gauss(lambda a: gauss(lambda b: gauss(lambda d: rhs(a, b, d), 0.0, z, 8), 0.0, y, 8), 0.0, x, 8) for x, y, z in pts]
    rows = [[x ** 3 * y * z, x * y * y * z, x * y * z ** 3] for x, y, z in pts]
    coef = np.linalg.lstsq(np.array(rows), np.array(vals), rcond=None)[0]
    return tuple(float(v) for v in coef)
