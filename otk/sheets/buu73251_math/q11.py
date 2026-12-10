"""ข้อ 11 — y = c₁e^{r₁x} + c₂e^{r₂x} (r₁, r₂ = −1, 1) solves ay″ + by′ + cy = 0 with a = 1, b = −(r₁ + r₂), c = r₁r₂: y″ − y = 0.

The answer is (a, b, c) = (1, 0, −1), scaled to a = 1. ``check`` samples e^{r₁x}, e^{r₂x} and their derivatives (finite
differences) and solves for (b, c) by least squares with a = 1.
"""

import math

import numpy as np

PARAMS = {"r1": -1.0, "r2": 1.0}
ANSWER = (1.0, 0.0, -1.0)
VARIANTS = [{"r1": 2.0}, {"r2": -3.0}, {"r1": 0.5, "r2": 2.0}]
TOL = 1e-5


def solve(r1=-1.0, r2=1.0):
    return (1.0, -(r1 + r2), r1 * r2)


def check(r1=-1.0, r2=1.0):
    h = 1e-4
    rows, rhs = [], []
    for r in (r1, r2):
        for x in (0.0, 0.5):
            y = math.exp(r * x)
            d1 = (math.exp(r * (x + h)) - math.exp(r * (x - h))) / (2 * h)
            d2 = (math.exp(r * (x + h)) - 2 * y + math.exp(r * (x - h))) / (h * h)
            rows.append([d1, y])
            rhs.append(-d2)
    (b, c), *_ = np.linalg.lstsq(np.array(rows), np.array(rhs), rcond=None)
    return (1.0, float(b), float(c))
