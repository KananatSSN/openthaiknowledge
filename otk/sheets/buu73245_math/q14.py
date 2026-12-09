"""ข้อ 14 — L⁻¹{(s − 2)/(s² + 2s − 5)} = e^{−t}(cosh √6t − (√6/2)sinh √6t) (s − b = (s + 1) − (b + 1) over (s + 1)² − 6, b = 2).

The answer is f at t = (0.5, 1.0, 2.0). ``check`` inverts F by the Talbot contour (buu73255 ``_lap``).
"""

import math

from otk.sheets.buu73255_math._lap import talbot

PARAMS = {"b": 2.0}
TS = (0.5, 1.0, 2.0)
VARIANTS = [{"b": -1.0}, {"b": 0.0}, {"b": 5.0}]
TOL = 1e-7


def solve(b=2.0):
    r = math.sqrt(6)
    return tuple(math.exp(-t) * (math.cosh(r * t) - (b + 1) / r * math.sinh(r * t)) for t in TS)


def check(b=2.0):
    return tuple(talbot(lambda s: (s - b) / (s * s + 2 * s - 5), t, sigma=2.0) for t in TS)


ANSWER = solve()
