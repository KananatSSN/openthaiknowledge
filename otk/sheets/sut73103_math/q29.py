"""ข้อ 29 — f(0) ของ L⁻¹{(s − c₀)/((s − r₁)(s − r₂))} = A + B = 1 (the leading coefficient of the numerator).

``check`` fits A and B by least squares (ข้อ 28's route) and adds them.
"""

import math

from .q28 import fit

PARAMS = {"c0": 1.0, "r1": 2.0, "r2": math.sqrt(3), "lead": 1.0}
ANSWER = 1.0
VARIANTS = [{"c0": 0.0}, {"r1": 3.0}, {"lead": 1.0, "r2": -1.0}]
TOL = 1e-8


def solve(c0=1.0, r1=2.0, r2=math.sqrt(3), lead=1.0):
    return lead


def check(c0=1.0, r1=2.0, r2=math.sqrt(3), lead=1.0):
    return sum(fit(c0, r1, r2))
