"""ข้อ 11 — L⁻¹{(n₂s² + n₁s + n₀)/((s + p)(s² + w²))} ((3, 2, 9), p = 1, w = 2): A = N(−p)/(p² + w²) = 2, and
N − A(s² + w²) = (s + p)(Bs + C) gives B = 1, C = 1: f = 2e^{−t} + cos 2t + (1/2) sin 2t.

The answer is f at t = 0.5, 1, 2.5. ``check`` inverts by the Talbot contour (buu73255 ``_lap``).
"""

import math

from otk.sheets.buu73255_math._lap import talbot

PARAMS = {"num": (3.0, 2.0, 9.0), "p": 1.0, "w": 2.0}
T = (0.5, 1.0, 2.5)
ANSWER = tuple(2 * math.exp(-t) + math.cos(2 * t) + 0.5 * math.sin(2 * t) for t in T)
VARIANTS = [{"num": (1.0, 0.0, 0.0)}, {"p": 3.0}, {"w": 1.0, "num": (0.0, 1.0, 4.0)}]
TOL = 1e-6


def solve(num=(3.0, 2.0, 9.0), p=1.0, w=2.0):
    n2, n1, n0 = num
    big_a = (n2 * p * p - n1 * p + n0) / (p * p + w * w)
    # N − A(s² + w²) = (n2 − A)s² + n1 s + (n0 − A w²) = (s + p)(Bs + C)
    b = n2 - big_a
    c = (n0 - big_a * w * w) / p
    return tuple(big_a * math.exp(-p * t) + b * math.cos(w * t) + c / w * math.sin(w * t) for t in T)


def check(num=(3.0, 2.0, 9.0), p=1.0, w=2.0):
    def big_f(s):
        return (num[0] * s * s + num[1] * s + num[2]) / ((s + p) * (s * s + w * w))

    return tuple(talbot(big_f, t) for t in T)
