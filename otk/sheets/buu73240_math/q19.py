"""ข้อ 19 — (2xy − sin x)dx + (x² − cos y)dy = 0 is exact (M_y = 2x = N_x): F = x²y + cos x − sin y = C.

The answer is the solution through (2, y₀) (y₀ = 0, C = cos 2) at x = 2.3, 2.6. ``solve`` solves F = C for y by bisection
(F is increasing in y while x² > 1); ``check`` integrates dy/dx = −M/N by RK4.
"""

import math

from otk.sheets._shared.calculus import trajectory

PARAMS = {"y0": 0.0}
XS = (2.3, 2.6)
VARIANTS = [{"y0": 0.5}, {"y0": -1.0}, {"y0": 2.0}]
TOL = 1e-8


def solve(y0=0.0):
    C = 4 * y0 + math.cos(2.0) - math.sin(y0)
    out = []
    for x in XS:
        lo, hi = -50.0, 50.0
        for _ in range(200):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if x * x * mid + math.cos(x) - math.sin(mid) < C else (lo, mid)
        out.append((lo + hi) / 2)
    return tuple(out)


def check(y0=0.0):
    return tuple(trajectory(lambda x, s: [-(2 * x * s[0] - math.sin(x)) / (x * x - math.cos(s[0]))], 2.0, [y0], XS, 2000))


ANSWER = solve()
