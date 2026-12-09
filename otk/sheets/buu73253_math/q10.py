"""ข้อ 10 — L⁻¹{(e^{−c₁s} + k e^{−c₂s})/(s − a)} (c₁ = 3, k = −3, c₂ = 6, a = 5) = e^{a(t−c₁)}u_{c₁}(t) + k e^{a(t−c₂)}u_{c₂}(t).

The answer is f at t = 1, 4, 5, 6.5. ``check`` inverts each delayed term by the Talbot contour, shifted past the pole at s = a (buu73255 ``_lap``).
"""

import math

from otk.sheets.buu73255_math._lap import invert

PARAMS = {"c1": 3.0, "k": -3.0, "c2": 6.0, "a": 5.0}
T = (1.0, 4.0, 5.0, 6.5)
ANSWER = (0.0, math.exp(5), math.exp(10), math.exp(17.5) - 3 * math.exp(2.5))
VARIANTS = [{"a": 1.0}, {"k": 2.0}, {"c1": 0.5, "c2": 2.0}]
TOL = 1e-6


def solve(c1=3.0, k=-3.0, c2=6.0, a=5.0):
    def f(t):
        return (math.exp(a * (t - c1)) if t >= c1 else 0.0) + (k * math.exp(a * (t - c2)) if t >= c2 else 0.0)

    return tuple(f(t) for t in T)


def check(c1=3.0, k=-3.0, c2=6.0, a=5.0):
    return invert([(lambda s: 1 / (s - a), c1), (lambda s: k / (s - a), c2)], T, sigma=max(a, 0.0) + 1)[0]
