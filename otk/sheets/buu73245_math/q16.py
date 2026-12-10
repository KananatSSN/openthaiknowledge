"""ข้อ 16 — L⁻¹{(6s² + 4s + 4)/(s²(s + 2))} = 1 + 2t + 5e^{−2t} (A/s + B/s² + C/(s + 2) with 2B = n₀, 2A + B = n₁, A + C = n₂).

The answer is f at t = (0.5, 1.0, 2.0). ``check`` inverts F by the Talbot contour (buu73255 ``_lap``).
"""

import math

from otk.sheets.buu73255_math._lap import talbot

PARAMS = {"num": (6.0, 4.0, 4.0)}
TS = (0.5, 1.0, 2.0)
VARIANTS = [{"num": (1.0, 0.0, 0.0)}, {"num": (0.0, 2.0, 2.0)}, {"num": (3.0, -1.0, 6.0)}]
TOL = 1e-7


def solve(num=(6.0, 4.0, 4.0)):
    n2, n1, n0 = num
    b = n0 / 2
    a = (n1 - b) / 2
    c = n2 - a
    return tuple(a + b * t + c * math.exp(-2 * t) for t in TS)


def check(num=(6.0, 4.0, 4.0)):
    return tuple(talbot(lambda s: (num[0] * s * s + num[1] * s + num[2]) / (s * s * (s + 2)), t) for t in TS)


ANSWER = solve()
