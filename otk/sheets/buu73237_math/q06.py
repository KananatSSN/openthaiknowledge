"""ข้อ 6 — ∫₁⁴ x sin x dx from the table with n = 3 (h = 1): the rule is not named. Trapezoid: 0.84/2 + 1.82 + 0.42 − 3.03/2 = 1.145;
midpoint (x = 1.5, 2.5, 3.5): 1.50 + 1.50 − 1.23 = 1.770.

The answer records both, (trapezoid, midpoint) = (1.145, 1.770). ``check`` recomputes both from the formula x sin x rounded to
two decimals, as the table is.
"""

import math

PARAMS = {"fs": (0.0, 0.24, 0.84, 1.50, 1.82, 1.50, 0.42, -1.23, -3.03)}
ANSWER = (1.145, 1.77)
VARIANTS = [{"fs": tuple(float(i) for i in range(9))}, {"fs": (1.0,) * 9}, {"fs": tuple((i / 2) ** 2 for i in range(9))}]
TOL = 1e-9
NOTE = "The paper does not name the rule for n = 3, and the transcriber left it blank; recorded as (trapezoid, midpoint)."


def solve(fs=PARAMS["fs"]):
    f = dict(zip((0, 0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4), fs))
    trap = f[1] / 2 + f[2] + f[3] + f[4] / 2
    mid = f[1.5] + f[2.5] + f[3.5]
    return (round(trap, 3), round(mid, 3))


def check(fs=PARAMS["fs"]):
    xs = [i / 2 for i in range(9)]
    if fs == PARAMS["fs"]:
        assert all(abs(round(x * math.sin(x), 2) - v) < 1e-9 for x, v in zip(xs, fs))
    trap = sum((fs[2 * k] + fs[2 * k + 2]) / 2 for k in (1, 2, 3))
    mid = sum(fs[2 * k + 1] for k in (1, 2, 3))
    return (round(trap, 3), round(mid, 3))
