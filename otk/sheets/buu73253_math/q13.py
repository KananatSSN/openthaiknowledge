"""ข้อ 13 — y″ + 3y′ + 2y = 1 − u_c(t), zero data (c = 1): Y = (1 − e^{−cs})/(s(s + 1)(s + 2)), so y = g(t) − u_c g(t − c) with
g = 1/2 − e^{−t} + (1/2)e^{−2t}; for t ≥ 1, y = (e − 1)e^{−t} + ((1 − e²)/2)e^{−2t}.

The answer is y at t = 0.5, 1.5, 3. ``check`` integrates with RK4, restarting at the break of the forcing.
"""

import math

from otk.sheets._shared.calculus import rk4

PARAMS = {"c": 1.0}
T = (0.5, 1.5, 3.0)
ANSWER = (0.5 - math.exp(-0.5) + 0.5 * math.exp(-1.0),
          (math.e - 1) * math.exp(-1.5) + (1 - math.e ** 2) / 2 * math.exp(-3.0),
          (math.e - 1) * math.exp(-3.0) + (1 - math.e ** 2) / 2 * math.exp(-6.0))
VARIANTS = [{"c": 0.25}, {"c": 2.0}, {"c": 0.75}]
TOL = 1e-7


def _g(t):
    return 0.5 - math.exp(-t) + 0.5 * math.exp(-2 * t) if t > 0 else 0.0


def solve(c=1.0):
    return tuple(_g(t) - _g(t - c) for t in T)


def check(c=1.0):
    stops = sorted({*T, c})
    state, t, out = [0.0, 0.0], 0.0, {}
    for stop in stops:
        level = 1.0 if (t + stop) / 2 < c else 0.0
        state = rk4(lambda x, s: [s[1], level - 3 * s[1] - 2 * s[0]], t, state, stop, steps=800)
        t = stop
        out[stop] = float(state[0])
    return tuple(out[t] for t in T)
