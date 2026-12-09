"""ข้อ 10 — ส่วนในจตุภาคที่ 1 ภายใน r = R (R = 2) และภายนอก r = 2 sin θ: ½∫₀^{π/2}(R² − 4sin²θ)dθ = πR²/4 − π/2 = π/2.

The answer is π/2. ``check`` integrates the region in Cartesian coordinates by Gauss quadrature (the small circle is
x² + (y − 1)² = 1).
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"R": 2.0}
ANSWER = math.pi / 2
VARIANTS = [{"R": 3.0}, {"R": 2.5}, {"R": 4.0}]
TOL = 1e-8


def solve(R=2.0):
    return math.pi * R * R / 4 - math.pi / 2


def check(R=2.0):
    # quarter disc minus the right half of the small disc (which lies inside the quarter disc for R ≥ 2)
    quarter = gauss(lambda u: R * R * math.cos(u) ** 2, 0.0, math.pi / 2, 64)          # x = R sin u
    half_small = gauss(lambda u: 2 * math.cos(u) ** 2, -math.pi / 2, math.pi / 2, 64)  # y − 1 = sin u
    return quarter - half_small / 2
