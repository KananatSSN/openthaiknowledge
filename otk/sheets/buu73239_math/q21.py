"""ข้อ 21 — L⁻¹{(s² − 4)/(s(s − 1)(s + 1))} = 4 − (3/2)eᵗ − (3/2)e^{−t} (residues m, (1 − m)/2, (1 − m)/2 at 0, 1, −1 for s² − m, m = 4).

The answer is f at t = (0.5, 1.0, 2.0). ``check`` inverts F by the Talbot contour (buu73255 ``_lap``).
"""

import math

from otk.sheets.buu73255_math._lap import talbot

PARAMS = {"m": 4.0}
TS = (0.5, 1.0, 2.0)
VARIANTS = [{"m": 0.0}, {"m": 1.0}, {"m": -2.0}]
TOL = 1e-7


def solve(m=4.0):
    return tuple(m + (1 - m) / 2 * (math.exp(t) + math.exp(-t)) for t in TS)


def check(m=4.0):
    return tuple(talbot(lambda s: (s * s - m) / (s * (s - 1) * (s + 1)), t) for t in TS)


ANSWER = solve()
