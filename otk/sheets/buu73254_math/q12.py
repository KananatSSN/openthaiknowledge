"""ข้อ 12 — L⁻¹{(e^{−c₁s} + k e^{−c₂s})/(s + a)} (c₁ = 2, k = −3, c₂ = 4, a = 3) = u_{c₁}e^{−a(t−c₁)} + k u_{c₂}e^{−a(t−c₂)}.

The answer is f at t = 1, 3, 5, 6.5. ``check`` inverts each delayed term by the Talbot contour (buu73255 ``_lap``).
"""

import math

from otk.sheets.buu73255_math._lap import invert

PARAMS = {"c1": 2.0, "k": -3.0, "c2": 4.0, "a": 3.0}
T = (1.0, 3.0, 5.0, 6.5)
ANSWER = (0.0, math.exp(-3), math.exp(-9) - 3 * math.exp(-3), math.exp(-13.5) - 3 * math.exp(-7.5))
VARIANTS = [{"a": 1.0}, {"k": 2.0}, {"c1": 0.5, "c2": 2.0}]
TOL = 1e-6


def solve(c1=2.0, k=-3.0, c2=4.0, a=3.0):
    def f(t):
        return (math.exp(-a * (t - c1)) if t >= c1 else 0.0) + (k * math.exp(-a * (t - c2)) if t >= c2 else 0.0)

    return tuple(f(t) for t in T)


def check(c1=2.0, k=-3.0, c2=4.0, a=3.0):
    return invert([(lambda s: 1 / (s + a), c1), (lambda s: k / (s + a), c2)], T)[0]
