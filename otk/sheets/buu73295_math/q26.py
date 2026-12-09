"""ข้อ 20 (digest 26) — w = x² sin y + y·5ˣ, x = sec t, y = √t + 5: dw/dt = (2x sin y + y ln 5·5ˣ)sec t tan t + (x² cos y + 5ˣ)/(2√t).

The answer is dw/dt at t = 0.5, 1. ``check`` differences w(x(t), y(t)) numerically.
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"b": 5.0}
TS = (0.5, 1.0)
VARIANTS = [{"b": 2.0}, {"b": 0.0}, {"b": -1.0}]
TOL = 1e-7


def solve(b=5.0):
    out = []
    for t in TS:
        x, y = 1 / math.cos(t), math.sqrt(t) + b
        dx, dy = math.tan(t) / math.cos(t), 1 / (2 * math.sqrt(t))
        out.append((2 * x * math.sin(y) + y * math.log(5) * 5 ** x) * dx + (x * x * math.cos(y) + 5 ** x) * dy)
    return tuple(out)


def check(b=5.0):
    def w(t):
        x, y = 1 / math.cos(t), math.sqrt(t) + b
        return x * x * math.sin(y) + y * 5 ** x

    return tuple(deriv(w, t) for t in TS)


ANSWER = solve()
