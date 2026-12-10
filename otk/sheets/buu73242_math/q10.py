"""ข้อ 10 — f = 5 (t < 2), 2 (2 ≤ t < 4), t (t ≥ 4): f = 5 − 3u₂(t) + (t − 2)u₄(t).

The answer is (b₀, m₀, b₁, m₁, b₂, m₂) for f = (b₀ + m₀t) + (b₁ + m₁t)u₂ + (b₂ + m₂t)u₄. ``solve`` subtracts consecutive pieces;
``check`` samples f and fits the six coefficients by least squares.
"""

import numpy as np

PARAMS = {"pieces": ((5.0, 0.0), (2.0, 0.0), (0.0, 1.0))}
BREAKS = (2.0, 4.0)
ANSWER = (5.0, 0.0, -3.0, 0.0, -2.0, 1.0)
VARIANTS = [{"pieces": ((1.0, 0.0), (0.0, 2.0), (3.0, -1.0))}, {"pieces": ((0.0, 0.0), (1.0, 0.0), (0.0, 0.0))},
            {"pieces": ((2.0, -1.0), (2.0, -1.0), (4.0, 3.0))}]
TOL = 1e-9


def solve(pieces=PARAMS["pieces"]):
    out = list(pieces[0])
    for (b0, m0), (b1, m1) in zip(pieces, pieces[1:]):
        out += [b1 - b0, m1 - m0]
    return tuple(out)


def check(pieces=PARAMS["pieces"]):
    def f(t):
        k = sum(1 for c in BREAKS if t >= c)
        return pieces[k][0] + pieces[k][1] * t

    ts = [0.17 * i for i in range(40)]
    rows = [[1.0, t] + [v for c in BREAKS for v in ((1.0, t) if t >= c else (0.0, 0.0))] for t in ts]
    coef = np.linalg.lstsq(np.array(rows), np.array([f(t) for t in ts]), rcond=None)[0]
    return tuple(float(v) for v in coef)
