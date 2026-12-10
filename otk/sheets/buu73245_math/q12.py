"""ข้อ 12 — L⁻¹{2/((s + 1)(s − 2))} = by convolution e^{−t} * 2e^{2t} = (2/3)(e^{2t} − e^{−t}) (for s − a: (2/(a + 1))(e^{at} − e^{−t})).

The answer is f at t = (0.5, 1.0, 2.0). ``check`` inverts F by the Talbot contour (buu73255 ``_lap``).
"""

import math

from otk.sheets.buu73255_math._lap import talbot

PARAMS = {"a": 2.0}
TS = (0.5, 1.0, 2.0)
VARIANTS = [{"a": 0.0}, {"a": 1.0}, {"a": -3.0}]
TOL = 1e-7


def solve(a=2.0):
    return tuple(2 / (a + 1) * (math.exp(a * t) - math.exp(-t)) for t in TS)


def check(a=2.0):
    return tuple(talbot(lambda s: 2 / ((s + 1) * (s - a)), t, sigma=a + 1 if a > 0 else 0.0) for t in TS)


ANSWER = solve()
