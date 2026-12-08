"""ข้อ 4 — c สำหรับ y(−π/2) = π: π/(−π/2) + cos(−π/2) = −2. ข้อ 3's family."""

import math

from . import q03

PARAMS = {"k": 1.0, "x0": -math.pi / 2, "y0": math.pi}
ANSWER = -2.0
VARIANTS = [{"y0": 1.0}, {"x0": -1.0}, {"k": 0.5}]
TOL = q03.TOL
solve = q03.solve
check = q03.check
