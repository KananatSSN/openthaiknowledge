"""ข้อ 11 — L⁻¹{(cs + d)/(s² + 2as + b)} (c = 1, d = −3, 2a = 4, b = 5): (s + 2 − 5)/((s + 2)² + 1), so
f = e^{−2t}(cos t − 5 sin t) (shared ``inverse_laplace_quadratic``).

The answer is f at t = 0.5, 1, 2. ``check`` inverts by the Talbot contour (buu73255 ``_lap``).
"""

import math

from otk.sheets._shared.calculus import inverse_laplace_quadratic
from otk.sheets.buu73255_math._lap import talbot

PARAMS = {"c": 1.0, "d": -3.0, "two_a": 4.0, "b": 5.0}
T = (0.5, 1.0, 2.0)
ANSWER = tuple(math.exp(-2 * t) * (math.cos(t) - 5 * math.sin(t)) for t in T)
VARIANTS = [{"d": 0.0}, {"b": 8.0}, {"c": 2.0, "two_a": 2.0}]
TOL = 1e-6


def solve(c=1.0, d=-3.0, two_a=4.0, b=5.0):
    lam, omega, big_c, big_s = inverse_laplace_quadratic(c, d, two_a, b)
    return tuple(math.exp(lam * t) * (big_c * math.cos(omega * t) + big_s * math.sin(omega * t)) for t in T)


def check(c=1.0, d=-3.0, two_a=4.0, b=5.0):
    return tuple(talbot(lambda s: (c * s + d) / (s * s + two_a * s + b), t) for t in T)
