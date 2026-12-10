"""ข้อ 35 — (x, y, z) = (3, √3, 2) ในพิกัดทรงกลม: ρ = 4, φ = arccos(z/ρ) = π/3, θ = arctan(y/x) = π/6.

``check`` uses numpy's norm and atan2 forms instead of arccos/arctan.
"""

import math

import numpy as np

PARAMS = {"x": 3.0, "y": math.sqrt(3), "z": 2.0}
ANSWER = (4.0, math.pi / 3, math.pi / 6)
VARIANTS = [{"z": -2.0}, {"x": 1.0}, {"x": 2.0, "y": 2.0, "z": 1.0}]
TOL = 1e-9


def solve(x=3.0, y=math.sqrt(3), z=2.0):
    rho = math.sqrt(x * x + y * y + z * z)
    return (rho, math.acos(z / rho), math.atan(y / x))


def check(x=3.0, y=math.sqrt(3), z=2.0):
    v = np.array([x, y, z])
    return (float(np.linalg.norm(v)), float(np.arctan2(np.hypot(x, y), z)), float(np.arctan2(y, x)))
