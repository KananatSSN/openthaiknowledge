"""ข้อ 14 — c สำหรับ y(1) = 2√2: c = 8, which is not among the printed options (0–4). ข้อ 13's family."""

import math

from .q13 import TOL, check, solve  # noqa: F401

PARAMS = {"a": 1.0, "x0": 1.0, "y0": 2 * math.sqrt(2)}
ANSWER = solve(**PARAMS)  # 8 up to rounding
VARIANTS = [{"y0": 1.0}, {"x0": 0.5}, {"a": 0.5}]
NOTE = "y(1) = 2√2 gives c = 8, which is not among the printed options (0–4); the key leaves the item blank."
