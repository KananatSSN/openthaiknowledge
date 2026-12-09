"""ข้อ 16 — the lamina between y = x² and y = c (c = 4), density δ = 10: "โมเมนต์รอบแกน x" may be the first moment
M_x = ∬δy dA = 10∫₋₂²(16 − x⁴)/2 dx = 256, or the moment of inertia I_x = ∬δy² dA = 10∫₋₂²(64 − x⁶)/3 dx = 5120/7.

The answer records both, (M_x, I_x). ``check`` integrates in y outside (the slice width 2√y) with y = s².
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"c": 4.0, "rho": 10.0}
ANSWER = (256.0, 5120 / 7)
VARIANTS = [{"c": 1.0}, {"rho": 1.0}, {"c": 9.0, "rho": 2.0}]
TOL = 1e-9
NOTE = ("'Moment about the x-axis' may mean the first moment or the moment of inertia; the transcriber left it blank. "
        "Recorded as (M_x, I_x).")


def solve(c=4.0, rho=10.0):
    a = math.sqrt(c)
    mx = rho * (c * c * 2 * a - 2 * a ** 5 / 5) / 2
    ix = rho * (c ** 3 * 2 * a - 2 * a ** 7 / 7) / 3
    return (mx, ix)


def check(c=4.0, rho=10.0):
    a = math.sqrt(c)
    # y = s², width 2s, dy = 2s ds
    mx = gauss(lambda s: rho * s * s * 2 * s * 2 * s, 0.0, a)
    ix = gauss(lambda s: rho * s ** 4 * 2 * s * 2 * s, 0.0, a)
    return (mx, ix)
