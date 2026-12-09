"""ข้อ 8 — r = sin θ/(1 + cos θ sin θ): r + r cos θ sin θ = sin θ; multiply by r: r² + (r cos θ)(r sin θ) = r sin θ, i.e. x² + xy + y² = y.

The answer is the coefficients of (x², xy, y², x, y) in x² + xy + y² + 0x − y = 0 (x² coefficient 1). ``check`` samples points of
the polar curve and takes the null vector of the design matrix (numpy SVD).
"""

import math

import numpy as np

PARAMS = {"k": 1.0}
ANSWER = (1.0, 1.0, 1.0, 0.0, -1.0)
VARIANTS = [{"k": 2.0}, {"k": 0.5}, {"k": -1.0}]
TOL = 1e-8


def solve(k=1.0):
    """r = sin θ/(1 + k cos θ sin θ) gives x² + k xy + y² − y = 0."""
    return (1.0, k, 1.0, 0.0, -1.0)


def check(k=1.0):
    rows = []
    for th in np.linspace(0.2, 2.9, 12):
        r = math.sin(th) / (1 + k * math.cos(th) * math.sin(th))
        x, y = r * math.cos(th), r * math.sin(th)
        rows.append([x * x, x * y, y * y, x, y])
    _, _, vt = np.linalg.svd(np.array(rows))
    v = vt[-1]
    return tuple(float(c / v[0]) for c in v)
