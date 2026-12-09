"""ข้อ 7 — Simpson ∫₁³f, n = 4 (h = 0.5): f(1, 1.5, 2, 2.5, 3) = (20, 50, 120, 30, 80) from the table:
(0.5/3)(20 + 200 + 240 + 120 + 80) = 110.

The answer is 110. ``check`` integrates the interpolating parabola of each panel pair by Gauss quadrature.
"""

import numpy as np

from otk.sheets._shared.calculus import gauss

PARAMS = {"fs": (20.0, 50.0, 120.0, 30.0, 80.0)}
ANSWER = 110.0
VARIANTS = [{"fs": (1.0, 1.0, 1.0, 1.0, 1.0)}, {"fs": (0.0, 10.0, 20.0, 30.0, 40.0)}, {"fs": (5.0, -1.0, 3.0, 0.0, 2.0)}]
TOL = 1e-9


def solve(fs=(20.0, 50.0, 120.0, 30.0, 80.0)):
    return 0.5 / 3 * (fs[0] + 4 * fs[1] + 2 * fs[2] + 4 * fs[3] + fs[4])


def check(fs=(20.0, 50.0, 120.0, 30.0, 80.0)):
    total = 0.0
    for k in (0, 2):
        xs = [1 + 0.5 * k, 1.5 + 0.5 * k, 2 + 0.5 * k]
        c = np.polyfit(xs, fs[k:k + 3], 2)
        total += gauss(lambda x: float(np.polyval(c, x)), xs[0], xs[2])
    return total
