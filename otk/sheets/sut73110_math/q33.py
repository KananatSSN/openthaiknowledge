"""ข้อ 33 — y″ + ω²y = k tan(ωx) (k = 1, ω = 1) โดยการแปรผันตัวพารามิเตอร์.

y_p = −(k/ω²) cos(ωx) ln|sec ωx + tan ωx|; the general solution adds C₁cos ωx + C₂sin ωx.
The answer is the coefficient −k/ω² = −1. ``check`` integrates from zero data with RK4 and fits
{cos ln(sec + tan), cos, sin}, keeping the first coefficient.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"k": 1.0, "w": 1.0}
ANSWER = -1.0
VARIANTS = [{"k": 3.0}, {"w": 2.0}, {"k": -2.0, "w": 0.5}]
TOL = 1e-6


def solve(k=1.0, w=1.0):
    return -k / (w * w)


def check(k=1.0, w=1.0):
    xs = sample(0.0, 1.0 / w)
    ys = trajectory(lambda x, s: [s[1], k * math.tan(w * x) - w * w * s[0]], 0.0, [0.0, 0.0], xs)
    basis = [lambda x: math.cos(w * x) * math.log(1 / math.cos(w * x) + math.tan(w * x)),
             lambda x: math.cos(w * x), lambda x: math.sin(w * x)]
    return project(xs, ys, basis)[0]
