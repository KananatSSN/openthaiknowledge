"""ข้อ 1.4 — −√3/2 − i/2 = cis(7π/6): ∘ = 12 (the smallest k with 7k/12 whole).

The answer is the order. ``solve`` uses the angle as a fraction of a turn; ``check`` multiplies until 1.
"""

import cmath
import math
from fractions import Fraction

PARAMS = {"t": (7, 12)}
ANSWER = 12
VARIANTS = [{"t": (1, 4)}, {"t": (5, 6)}, {"t": (3, 8)}]


def solve(t=(7, 12)):
    return Fraction(*t).denominator


def check(t=(7, 12)):
    z = cmath.exp(2j * math.pi * t[0] / t[1])
    k, w = 1, z
    while abs(w - 1) > 1e-9:
        w, k = w * z, k + 1
    return k
