"""ข้อ 9 — y″ + w²y = a x² + b e^{−x} (w² = 4, a = 4, b = 10) by undetermined coefficients:
y_p = (a/w²)x² − 2a/w⁴ + (b/(1 + w²))e^{−x} = x² − 1/2 + 2e^{−x}.

The answer is the coefficients of (x², 1, e^{−x}): (1, −1/2, 2). ``check`` integrates from zero data with RK4 and fits
{x², 1, e^{−x}, cos wx, sin wx}.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"w2": 4.0, "a": 4.0, "b": 10.0}
ANSWER = (1.0, -0.5, 2.0)
VARIANTS = [{"w2": 1.0}, {"a": 2.0}, {"w2": 9.0, "b": 5.0}]
TOL = 1e-6


def solve(w2=4.0, a=4.0, b=10.0):
    return (a / w2, -2 * a / w2 ** 2, b / (1 + w2))


def check(w2=4.0, a=4.0, b=10.0):
    w = math.sqrt(w2)
    xs = sample(0.0, 2.0, 14)
    ys = trajectory(lambda x, s: [s[1], a * x * x + b * math.exp(-x) - w2 * s[0]], 0.0, [0.0, 0.0], xs)
    basis = [lambda x: x * x, lambda x: 1.0, lambda x: math.exp(-x), lambda x: math.cos(w * x), lambda x: math.sin(w * x)]
    return project(xs, ys, basis)[:3]
