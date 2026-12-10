"""ข้อ 16 — y″ + w²y = csc(wx) (w = 2) by variation of parameters: y_p = −(x/w)cos wx + (1/w²) sin wx ln|sin wx|.

The answer is the coefficients of (x cos wx, sin wx ln|sin wx|): (−1/2, 1/4). ``check`` integrates from x₀ = π/(4w) with
RK4 and fits {x cos wx, sin wx ln sin wx, cos wx, sin wx}.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"w": 2.0}
ANSWER = (-0.5, 0.25)
VARIANTS = [{"w": 1.0}, {"w": 3.0}, {"w": 0.5}]
TOL = 1e-6


def solve(w=2.0):
    return (-1 / w, 1 / w ** 2)


def check(w=2.0):
    x0 = math.pi / (4 * w)
    xs = sample(x0, 2.5 * x0, 12)
    ys = trajectory(lambda x, s: [s[1], 1 / math.sin(w * x) - w * w * s[0]], x0, [0.0, 0.0], xs)
    basis = [lambda x: x * math.cos(w * x), lambda x: math.sin(w * x) * math.log(math.sin(w * x)),
             lambda x: math.cos(w * x), lambda x: math.sin(w * x)]
    return project(xs, ys, basis)[:2]
