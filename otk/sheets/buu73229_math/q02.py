"""ข้อ 2 — x = √t, y = 1 − t (t ≥ 0): y = 1 − x² for x ≥ 0, starting at (0, 1) when t = 0 and moving right and down as t grows,
crossing the x-axis at (1, 0).

A sketch with no printed answer; recorded as (start point, coefficient of x², x-intercept, direction of x as t grows).
``check`` samples the curve and fits y on x (numpy).
"""

import math

import numpy as np

PARAMS = {"c": 1.0}
ANSWER = ((0.0, 1.0), -1.0, 1.0, 1)
VARIANTS = [{"c": 4.0}, {"c": -1.0}, {"c": 2.0}]
TOL = 1e-7
NOTE = "A sketch; recorded as the key features that fix it."


def solve(c=1.0):
    return ((0.0, c), -1.0, math.sqrt(c) if c > 0 else None, 1)


def check(c=1.0):
    ts = np.linspace(0, 4, 9)
    xs, ys = np.sqrt(ts), c - ts
    a, b, k = np.polyfit(xs, ys, 2)
    root = math.sqrt(-k / a) if -k / a > 0 else None
    return ((float(xs[0]), float(ys[0])), float(a), root, 1 if xs[-1] > xs[0] else -1)
