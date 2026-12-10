"""ข้อ 22 — z = 2y cos x, x = 3√t, y = 2 tan t: dz/dt = z_x x′ + z_y y′ = −2y sin x·3/(2√t) + 2cos x·2sec²t
= 4sec²t cos(3√t) − 6 tan t sin(3√t)/√t.

The answer is dz/dt at t = 0.3, 0.7, 1.2. ``check`` differences z(t) directly (buu73217 ``_num.deriv``).
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"a": 3.0}
TS = (0.3, 0.7, 1.2)
VARIANTS = [{"a": 1.0}, {"a": 2.0}, {"a": 0.5}]
TOL = 1e-6


def solve(a=3.0):
    return tuple(4 / math.cos(t) ** 2 * math.cos(a * math.sqrt(t)) - 2 * a * math.tan(t) * math.sin(a * math.sqrt(t)) / math.sqrt(t)
                 for t in TS)


def check(a=3.0):
    return tuple(deriv(lambda s: 2 * (2 * math.tan(s)) * math.cos(a * math.sqrt(s)), t) for t in TS)


ANSWER = solve()
