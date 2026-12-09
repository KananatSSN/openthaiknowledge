"""ข้อ 13 — L⁻¹{(s + d)/(s² + 2as + b)} (d = 8, a = 2, b = 2, real roots): (s + a + (d − a))/((s + a)² − μ²) with
μ = √(a² − b) = √2, so f = e^{−at}(cosh μt + ((d − a)/μ) sinh μt) = e^{−2t}(cosh √2t + 3√2 sinh √2t).

The answer is f at t = 0.5, 1, 2. ``check`` inverts by the Talbot contour (buu73255 ``_lap``).
"""

import math

from otk.sheets.buu73255_math._lap import talbot

PARAMS = {"d": 8.0, "a": 2.0, "b": 2.0}
T = (0.5, 1.0, 2.0)
ANSWER = tuple(math.exp(-2 * t) * (math.cosh(math.sqrt(2) * t) + 3 * math.sqrt(2) * math.sinh(math.sqrt(2) * t)) for t in T)
VARIANTS = [{"d": 0.0}, {"b": 3.0}, {"a": 3.0, "b": 5.0}]
TOL = 1e-6


def solve(d=8.0, a=2.0, b=2.0):
    mu = math.sqrt(a * a - b)
    return tuple(math.exp(-a * t) * (math.cosh(mu * t) + (d - a) / mu * math.sinh(mu * t)) for t in T)


def check(d=8.0, a=2.0, b=2.0):
    return tuple(talbot(lambda s: (s + d) / (s * s + 2 * a * s + b), t) for t in T)
