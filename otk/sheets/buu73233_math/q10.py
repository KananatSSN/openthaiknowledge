"""ข้อ 10 — r(t) = 4 sin t i + 3t j + 4 cos t k from (0, 0, 4) (t = 0): the printed end (0, 6π, −4) is not on the curve (t = 2π gives
(0, 6π, 4)). Following y = 3t, the end is t = 2π; |r′| = √(16 + 9) = 5, so the length is 10π.

The answer is 10π. ``check`` integrates |r′(t)| (numeric derivatives) by Gauss quadrature on [0, y_end/3].
"""

import math

from otk.sheets._shared.calculus import gauss
from otk.sheets.buu73217_math._num import deriv

PARAMS = {"y_end": 6 * math.pi}
ANSWER = 10 * math.pi
VARIANTS = [{"y_end": 3 * math.pi}, {"y_end": 3.0}, {"y_end": 12 * math.pi}]
TOL = 1e-8
NOTE = ("The printed end point (0, 6π, −4) is not on the curve; read by its y-coordinate as t = 2π (the point (0, 6π, 4)). "
        "The transcriber left this blank.")


def solve(y_end=6 * math.pi):
    return 5 * y_end / 3


def check(y_end=6 * math.pi):
    comps = (lambda t: 4 * math.sin(t), lambda t: 3 * t, lambda t: 4 * math.cos(t))
    return gauss(lambda t: math.sqrt(sum(deriv(f, t) ** 2 for f in comps)), 0.0, y_end / 3, 64)
