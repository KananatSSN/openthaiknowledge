"""ข้อ 15 — y″ + 4y′ + 3y = 1 − u_{c₁}(t) + u_{c₂}(t), zero data (c₁ = 2, c₂ = 6): Y = (1 − e^{−c₁s} + e^{−c₂s})/(s(s + 1)(s + 3)),
so y = g(t) − u_{c₁}g(t − c₁) + u_{c₂}g(t − c₂) with g = 1/3 − (1/2)e^{−t} + (1/6)e^{−3t}.

The answer is y at t = 1, 3, 5, 7, 9. ``check`` integrates with RK4, restarting at each break of the forcing.
"""

import math

from otk.sheets._shared.calculus import rk4

PARAMS = {"c1": 2.0, "c2": 6.0}
T = (1.0, 3.0, 5.0, 7.0, 9.0)
VARIANTS = [{"c1": 1.5}, {"c2": 4.0}, {"c1": 0.5, "c2": 8.0}]
TOL = 1e-7


def _g(t):
    return 1 / 3 - 0.5 * math.exp(-t) + math.exp(-3 * t) / 6 if t > 0 else 0.0


def solve(c1=2.0, c2=6.0):
    return tuple(_g(t) - _g(t - c1) + _g(t - c2) for t in T)


def check(c1=2.0, c2=6.0):
    def force(t):
        return 1.0 - (1.0 if t >= c1 else 0.0) + (1.0 if t >= c2 else 0.0)

    stops = sorted({*T, c1, c2})
    state, t, out = [0.0, 0.0], 0.0, {}
    for stop in stops:
        mid = (t + stop) / 2
        level = force(mid)
        state = rk4(lambda x, s: [s[1], level - 4 * s[1] - 3 * s[0]], t, state, stop, steps=800)
        t = stop
        out[stop] = float(state[0])
    return tuple(out[t] for t in T)


ANSWER = solve()
