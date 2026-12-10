"""ข้อ 1 — ขอบเขตของ φ ของ ∫_{−R}^{R}∫₀^{√(R²−x²)}∫₀^{√(R²−x²−y²)} … (R = 2) ในพิกัดทรงกลม.

The region is the part of the ball with y ≥ 0 and z ≥ 0 (z_floor = 0); z ≥ 0 means
0 ≤ φ ≤ π/2. With no floor on z (z_floor = None, the whole ball's height) φ runs to π.
The answer is (φ_min, φ_max) = (0, π/2). ``check`` samples points of the region.
"""

import math

from ._region import sampled_angles

PARAMS = {"R": 2.0, "z_floor": 0.0}
ANSWER = (0.0, math.pi / 2)
VARIANTS = [{"R": 1.0}, {"R": 3.0, "z_floor": None}, {"z_floor": None}]


def solve(R=2.0, z_floor=0.0):
    return (0.0, math.pi / 2 if z_floor == 0 else math.pi)


def check(R=2.0, z_floor=0.0):
    angles = sampled_angles(R, lambda x, y, z: y >= 0 and (z_floor is None or z >= z_floor))
    return angles[:2]
