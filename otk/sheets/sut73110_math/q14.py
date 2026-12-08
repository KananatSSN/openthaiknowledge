"""ข้อ 14 — c สำหรับ y(π) = 1: 1/2 + cos π = −1/2. ข้อ 13's family."""

import math

from .q13 import TOL, check, solve  # noqa: F401

PARAMS = {"k": 1.0, "x0": math.pi, "y0": 1.0}
ANSWER = -0.5
VARIANTS = [{"y0": 2.0}, {"x0": 2.0}, {"k": 0.5}]
