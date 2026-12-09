"""ข้อ 11 — x₀y₀z₀ ของจุดศูนย์กลางของ x² + y² + z² − 4√2x + 6√3y − √2z + 35 = 0: (2√2, −3√3, √2/2), product −6√3.

``check`` takes the center from sut72901 q11's numpy solve.
"""

import math

from otk.sheets.sut72901_math import q11

PARAMS = {"D": -4 * math.sqrt(2), "E": 6 * math.sqrt(3), "F": -math.sqrt(2), "G": 35.0}
ANSWER = -6 * math.sqrt(3)
VARIANTS = [{"D": 2.0}, {"E": -2.0}, {"F": 4.0, "G": 0.0}]
TOL = 1e-9


def solve(D=-4 * math.sqrt(2), E=6 * math.sqrt(3), F=-math.sqrt(2), G=35.0):
    return (-D / 2) * (-E / 2) * (-F / 2)


def check(D=-4 * math.sqrt(2), E=6 * math.sqrt(3), F=-math.sqrt(2), G=35.0):
    x, y, z = q11.check(D, E, F, G)
    return x * y * z
