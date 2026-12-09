"""ข้อ 18 — y″ − y = 2u₁(t) − u₃(t), y(0) = 1, y′(0) = 4: the free part is (5/2)eᵗ − (3/2)e^{−t}; a unit step at c adds
cosh(t − c) − 1 (from 1/(s(s² − 1)) = −1/s + s/(s² − 1)):
y = (5/2)eᵗ − (3/2)e^{−t} + 2u₁(t)(cosh(t − 1) − 1) − u₃(t)(cosh(t − 3) − 1).

The answer is y at t = 0.5, 2, 4. ``check`` integrates by RK4 with step boundaries at the switch times.
"""

import math

from otk.sheets._shared.calculus import rk4

PARAMS = {"y0": 1.0, "v0": 4.0}
TS = (0.5, 2.0, 4.0)
VARIANTS = [{"y0": 0.0, "v0": 0.0}, {"v0": -1.0}, {"y0": 2.0, "v0": 2.0}]
TOL = 1e-8


def solve(y0=1.0, v0=4.0):
    c1, c2 = (y0 + v0) / 2, (y0 - v0) / 2
    out = []
    for t in TS:
        y = c1 * math.exp(t) + c2 * math.exp(-t)
        if t > 1:
            y += 2 * (math.cosh(t - 1) - 1)
        if t > 3:
            y -= math.cosh(t - 3) - 1
        out.append(y)
    return tuple(out)


def check(y0=1.0, v0=4.0):
    def force(t):
        return (2.0 if t >= 1 else 0.0) - (1.0 if t >= 3 else 0.0)

    out = []
    for t in TS:
        edges = [0.0] + [c for c in (1.0, 3.0) if c < t] + [t]
        state = [y0, v0]
        for lo, hi in zip(edges, edges[1:]):
            mid_force = force((lo + hi) / 2)
            state = rk4(lambda s, v: [v[1], v[0] + mid_force], lo, state, hi, 4000)
        out.append(float(state[0]))
    return tuple(out)


ANSWER = solve()
