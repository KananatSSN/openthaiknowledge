"""ข้อ 13 (digest 17) — first quadrant, inside r = R (R = 5) and outside r = R sin 2θ, between the petal and the y-axis:
½∫_{π/4}^{π/2}(R² − R² sin²2θ)dθ = (R²/2)(π/8) = 25π/16.

The paper asks for the integral only; the answer records its value 25π/16. ``check`` integrates in Cartesian coordinates: the
sector between θ = π/4 and π/2 of the disc, minus the part of the petal there (Gauss in θ of ½r² for the petal, the sector
exactly as a sector by Gauss in x).
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"R": 5.0}
ANSWER = 25 * math.pi / 16
VARIANTS = [{"R": 1.0}, {"R": 2.0}, {"R": 10.0}]
TOL = 1e-9
NOTE = "The paper asks for the integral only; the recorded answer is its value."


def solve(R=5.0):
    return R * R / 2 * math.pi / 8


def check(R=5.0):
    # the sector π/4 ≤ θ ≤ π/2 of the disc: between y = x and the circle, x from 0 to R/√2
    sector = gauss(lambda x: math.sqrt(R * R - x * x) - x, 0.0, R / math.sqrt(2), 64)
    petal = gauss(lambda t: 0.5 * (R * math.sin(2 * t)) ** 2, math.pi / 4, math.pi / 2, 64)
    return sector - petal
