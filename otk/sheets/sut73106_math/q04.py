"""ข้อ 4 — y″ + ω²y = k sec(ωx) (k = 1, ω = 1) โดยการแปรผันตัวพารามิเตอร์.

Variation of parameters gives the particular solution
y_p = (k/ω²) cos(ωx) ln|cos(ωx)| + (k/ω) x sin(ωx), the one with y_p(0) = y_p′(0) = 0;
the general solution adds C₁cos ωx + C₂sin ωx. The answer is the coefficients
(k/ω², k/ω) = (1, 1): y = C₁cos x + C₂sin x + cos x ln|cos x| + x sin x.

``check`` integrates from zero initial data with RK4 and fits the samples to
{cos ln cos, x sin, cos, sin}, keeping the first two coefficients.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"k": 1.0, "w": 1.0}
ANSWER = (1.0, 1.0)
VARIANTS = [{"k": 3.0}, {"w": 2.0}, {"k": -2.0, "w": 0.5}]
TOL = 1e-6


def solve(k=1.0, w=1.0):
    return (k / (w * w), k / w)


def check(k=1.0, w=1.0):
    xs = sample(0.0, 1.0 / w)
    ys = trajectory(lambda x, s: [s[1], k / math.cos(w * x) - w * w * s[0]], 0.0, [0.0, 0.0], xs)
    basis = [lambda x: math.cos(w * x) * math.log(math.cos(w * x)), lambda x: x * math.sin(w * x),
             lambda x: math.cos(w * x), lambda x: math.sin(w * x)]
    return project(xs, ys, basis)[:2]
