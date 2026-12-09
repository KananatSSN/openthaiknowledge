"""ข้อ 16 — y′ − 4y = 4u_c(t), y(0) = 0 (c = 2): Y = 4e^{−cs}/(s(s − 4)) = e^{−cs}(1/(s − 4) − 1/s), y = (e^{4(t−c)} − 1)u_c(t).

The answer is y at t = 1, 2.5, 3. ``check`` integrates by RK4, with a step boundary at the switch-on time c.
"""

import math

from otk.sheets._shared.calculus import rk4

PARAMS = {"c": 2.0}
TS = (1.0, 2.5, 3.0)
VARIANTS = [{"c": 1.0}, {"c": 0.5}, {"c": 2.8}]
TOL = 1e-8


def solve(c=2.0):
    return tuple(math.exp(4 * (t - c)) - 1 if t > c else 0.0 for t in TS)


def check(c=2.0):
    def run(t0, y0, t1, on):
        return float(rk4(lambda t, s: [4 * s[0] + (4.0 if on else 0.0)], t0, [y0], t1, 4000)[0])

    out = []
    for t in TS:
        if t <= c:
            out.append(run(0.0, 0.0, t, False))
        else:
            out.append(run(c, run(0.0, 0.0, c, False), t, True))
    return tuple(out)


ANSWER = solve()
