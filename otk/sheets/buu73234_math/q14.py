"""ข้อ 14 — กฎของซิมป์สัน ∫₀⁸f, n = 4 (h = 2) จากกราฟ f(0, 2, 4, 6, 8) = (6, 4, 2, 3, 1): (2/3)(6 + 16 + 4 + 12 + 1) = 26.

The answer is 26.00. ``check`` integrates the interpolating parabola of each panel pair by Gauss quadrature.
"""

import numpy as np

from otk.sheets._shared.calculus import gauss

PARAMS = {"fs": (6.0, 4.0, 2.0, 3.0, 1.0)}
ANSWER = 26.0
VARIANTS = [{"fs": (1.0, 1.0, 1.0, 1.0, 1.0)}, {"fs": (0.0, 2.0, 4.0, 6.0, 8.0)}, {"fs": (5.0, -1.0, 3.0, 0.0, 2.0)}]
TOL = 1e-9


def solve(fs=(6.0, 4.0, 2.0, 3.0, 1.0)):
    return round(2 / 3 * (fs[0] + 4 * fs[1] + 2 * fs[2] + 4 * fs[3] + fs[4]), 2)


def check(fs=(6.0, 4.0, 2.0, 3.0, 1.0)):
    total = 0.0
    for k in (0, 2):
        xs = [2.0 * k, 2.0 * k + 2, 2.0 * k + 4]
        c = np.polyfit(xs, fs[k:k + 3], 2)
        total += gauss(lambda x: float(np.polyval(c, x)), xs[0], xs[2])
    return round(total, 2)
