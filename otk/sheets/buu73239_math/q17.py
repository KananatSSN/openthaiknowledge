"""ข้อ 17 — L⁻¹{2/s³} = t².

The answer is f at t = (0.5, 1.0, 2.0). ``check`` inverts F by the Talbot contour (buu73255 ``_lap``).
"""

import math

from otk.sheets.buu73255_math._lap import talbot

PARAMS = {"n": 2}
TS = (0.5, 1.0, 2.0)
VARIANTS = [{"n": 0}, {"n": 1}, {"n": 4}]
TOL = 1e-7


def solve(n=2):
    return tuple(t ** n for t in TS)


def check(n=2):
    return tuple(talbot(lambda s: math.factorial(n) / s ** (n + 1), t) for t in TS)


ANSWER = solve()
