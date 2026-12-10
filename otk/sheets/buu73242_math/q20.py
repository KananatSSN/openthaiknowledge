"""ข้อ 15 (digest 20) — u_xx = cxe^t (c = 2): integrating twice in x, u = (c/6)x³e^t + xf(t) + g(t) = (x³/3)e^t + xf(t) + g(t).

The answer is the coefficient of x³e^t. ``check`` integrates the right side twice in x by Gauss quadrature at sample points
and fits x³e^t by least squares.
"""

import math

import numpy as np

from otk.sheets._shared.calculus import gauss

PARAMS = {"c": 2.0}
ANSWER = 1 / 3
VARIANTS = [{"c": 6.0}, {"c": -3.0}, {"c": 1.0}]
TOL = 1e-10


def solve(c=2.0):
    return c / 6


def check(c=2.0):
    pts = [(0.5, 0.2), (1.0, -0.3), (1.7, 0.8), (2.2, 0.0)]
    vals = [gauss(lambda s: gauss(lambda r: c * r * math.exp(t), 0.0, s, 8), 0.0, x, 8) for x, t in pts]
    coef = np.linalg.lstsq(np.array([[x ** 3 * math.exp(t)] for x, t in pts]), np.array(vals), rcond=None)[0]
    return float(coef[0])
