"""ข้อ 13 — L⁻¹{(s + 2)/(s² + 4s − 5)} = (1/2)(e^{−5t} + eᵗ) (residues (1 + b)/6 at 1 and (5 − b)/6 at −5 for s + b, b = 2).

The answer is f at t = (0.5, 1.0, 2.0). ``check`` inverts F by the Talbot contour (buu73255 ``_lap``).
"""

import math

from otk.sheets.buu73255_math._lap import talbot

PARAMS = {"b": 2.0}
TS = (0.5, 1.0, 2.0)
VARIANTS = [{"b": 0.0}, {"b": 5.0}, {"b": -1.0}]
TOL = 1e-7


def solve(b=2.0):
    return tuple((1 + b) / 6 * math.exp(t) + (5 - b) / 6 * math.exp(-5 * t) for t in TS)


def check(b=2.0):
    return tuple(talbot(lambda s: (s + b) / (s * s + 4 * s - 5), t, sigma=2.0) for t in TS)


ANSWER = solve()
