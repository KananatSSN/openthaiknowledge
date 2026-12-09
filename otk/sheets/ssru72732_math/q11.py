"""ข้อ 2 (digest 11) — r = 1/(sin θ + cos θ) + 1/(sin θ − cos θ) = 2 sin θ/(sin²θ − cos²θ): r(sin²θ − cos²θ) = 2 sin θ; times r,
y² − x² = 2y.

The answer is the coefficients of (x², xy, y², x, y) in −x² + y² − 2y = 0, scaled so y² has 1. ``check`` samples the polar curve and
takes the null vector of the design matrix (numpy SVD).
"""

import math

import numpy as np

PARAMS = {"k": 1.0}
ANSWER = (-1.0, 0.0, 1.0, 0.0, -2.0)
VARIANTS = [{"k": 2.0}, {"k": 0.5}, {"k": -1.0}]
TOL = 1e-7


def solve(k=1.0):
    """With k/(sin θ + cos θ) + k/(sin θ − cos θ): y² − x² = 2ky."""
    return (-1.0, 0.0, 1.0, 0.0, -2 * k)


def check(k=1.0):
    rows = []
    for th in np.linspace(0.9, 2.2, 14):
        s, c = math.sin(th), math.cos(th)
        if abs(s - c) < 1e-3 or abs(s + c) < 1e-3:
            continue
        r = k / (s + c) + k / (s - c)
        x, y = r * c, r * s
        rows.append([x * x, x * y, y * y, x, y])
    _, _, vt = np.linalg.svd(np.array(rows))
    v = vt[-1]
    return tuple(float(t / v[2]) + 0.0 for t in v)
