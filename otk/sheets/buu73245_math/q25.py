"""ข้อ 15 (digest 25) — u_yx = e^{kx} (k = 2): integrating in x and then y, u = (1/k)ye^{kx} + F(x) + G(y) = (1/2)ye^{2x} + F(x) + G(y).

The answer is the coefficient of ye^{kx}. ``check`` integrates e^{kx} over [0, x] × [0, y] by Gauss quadrature at sample points
and fits (ye^{kx}, y) by least squares (the second part belongs to G(y)).
"""

import math

import numpy as np

from otk.sheets._shared.calculus import gauss

PARAMS = {"k": 2.0}
ANSWER = 0.5
VARIANTS = [{"k": 1.0}, {"k": -1.0}, {"k": 3.0}]
TOL = 1e-9


def solve(k=2.0):
    return 1 / k


def check(k=2.0):
    pts = [(0.5, 0.3), (1.0, -0.7), (1.4, 1.2), (0.2, 2.0)]
    vals = [gauss(lambda r: gauss(lambda s: math.exp(k * s), 0.0, x, 16), 0.0, y, 8) for x, y in pts]
    coef = np.linalg.lstsq(np.array([[y * math.exp(k * x), y] for x, y in pts]), np.array(vals), rcond=None)[0]
    return float(coef[0])
