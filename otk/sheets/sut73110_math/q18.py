"""ข้อ 18 — c สำหรับ y(π/2) = 0: 0 − π/2 = −π/2. ข้อ 17's family."""

import math

from .q17 import TOL, check, solve  # noqa: F401

PARAMS = {"k": 1.0, "x0": math.pi / 2, "y0": 0.0}
ANSWER = -math.pi / 2
VARIANTS = [{"y0": 1.0}, {"x0": 1.0}, {"k": 3.0}]
