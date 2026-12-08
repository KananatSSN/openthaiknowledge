"""ข้อ 12 — ค่า c สำหรับ y(e) = 0: sin 0 − ln e = −1. Same family as ข้อ 11."""

import math

from . import q11

PARAMS = {"a": 1.0, "x0": math.e, "y0": 0.0}
ANSWER = -1.0
VARIANTS = [{"x0": 1.0}, {"y0": 1.0}, {"a": 0.5}]
TOL = q11.TOL
solve = q11.solve
check = q11.check
