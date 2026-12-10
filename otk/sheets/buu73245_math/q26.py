"""ข้อ 16 (digest 26) — u_t − cu_x = u, u(x, 0) = eˣ (c = 2): along x = x₀ − ct, du/dt = u, so u = e^{x₀}eᵗ = e^{x + ct + t} = e^{x + 3t}.

The answer is u at (x, t) = (0, 0.5), (1, 1), (−1, 0.3). ``check`` finds each characteristic's foot by bisection and integrates
du/dt = u along it by RK4.
"""

import math

from otk.sheets._shared.calculus import rk4

PARAMS = {"c": 2.0}
PTS = ((0.0, 0.5), (1.0, 1.0), (-1.0, 0.3))
VARIANTS = [{"c": 0.0}, {"c": -1.0}, {"c": 0.5}]
TOL = 1e-8


def solve(c=2.0):
    return tuple(math.exp(x + (c + 1) * t) for x, t in PTS)


def check(c=2.0):
    out = []
    for x, t in PTS:
        lo, hi = -100.0, 100.0
        for _ in range(200):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if mid - c * t < x else (lo, mid)
        x0 = (lo + hi) / 2
        out.append(float(rk4(lambda s, v: [v[0]], 0.0, [math.exp(x0)], t, 2000)[0]))
    return tuple(out)


ANSWER = solve()
