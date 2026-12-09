"""ข้อ 10 — r = tan θ/(r − cos θ + k sin θ) (k = 2): r² − r cos θ + k r sin θ = tan θ, i.e. x² + y² − x + ky = y/x, or
x³ + xy² − x² + kxy − y = 0.

The answer is the coefficients of (x³, xy², x², xy, y), scaled so x³ has 1. ``check`` samples points of the polar curve (r from
the quadratic in r) and takes the null vector of the design matrix (numpy SVD).
"""

import math

import numpy as np

PARAMS = {"k": 2.0}
ANSWER = (1.0, 1.0, -1.0, 2.0, -1.0)
VARIANTS = [{"k": 0.0}, {"k": -1.0}, {"k": 3.0}]
TOL = 1e-7


def solve(k=2.0):
    return (1.0, 1.0, -1.0, k, -1.0)


def check(k=2.0):
    rows = []
    for th in np.linspace(0.2, 1.3, 14):
        b = -math.cos(th) + k * math.sin(th)
        r = (-b + math.sqrt(b * b + 4 * math.tan(th))) / 2         # r² + b r − tan θ = 0, the positive root
        x, y = r * math.cos(th), r * math.sin(th)
        rows.append([x ** 3, x * y * y, x * x, x * y, y])
    _, _, vt = np.linalg.svd(np.array(rows))
    v = vt[-1]
    return tuple(float(c / v[0]) for c in v)
