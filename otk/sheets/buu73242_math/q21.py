"""ข้อ 16 (digest 21) — u_t + cu_x = 1, u(x, 0) = cos x (c = 3): along x = x₀ + ct, du/dt = 1, so u = t + cos(x − ct).

The answer is u at (x, t) = (1, 1), (0.5, 2), (−1, 0.3). ``check`` finds each characteristic's foot by bisection and integrates
du/dt = 1 along it by RK4.
"""

import math

from otk.sheets._shared.calculus import rk4

PARAMS = {"c": 3.0}
PTS = ((1.0, 1.0), (0.5, 2.0), (-1.0, 0.3))
VARIANTS = [{"c": 1.0}, {"c": -2.0}, {"c": 0.5}]
TOL = 1e-9


def solve(c=3.0):
    return tuple(t + math.cos(x - c * t) for x, t in PTS)


def check(c=3.0):
    out = []
    for x, t in PTS:
        lo, hi = -100.0, 100.0
        for _ in range(200):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if mid + c * t < x else (lo, mid)
        x0 = (lo + hi) / 2
        out.append(float(rk4(lambda s, v: [1.0], 0.0, [math.cos(x0)], t, 50)[0]))
    return tuple(out)


ANSWER = solve()
