"""ข้อ 8 — ขอบเขตของ φ: z ≥ 0 gives 0 ≤ φ ≤ π/2 (same family as sut73108_math ข้อ 01; its solve and check)."""

import math

from otk.sheets.sut73108_math.q01 import check, solve  # noqa: F401


PARAMS = {"R": 4.0, "z_floor": 0.0}
ANSWER = (0.0, math.pi / 2)
VARIANTS = [{"R": 1.0}, {"z_floor": None}, {"R": 2.0, "z_floor": None}]
