"""ข้อ 17 — proj_v u สำหรับ u = ⟨2, −1, 2⟩, v = ⟨4, 1, −8⟩: (−9/81)v = ⟨−4/9, −1/9, 8/9⟩ (the family of sut72901_math.q20; its solve and check)."""

import math  # noqa: F401

from otk.sheets.sut72901_math.q20 import TOL, check, solve  # noqa: F401

PARAMS = {"u": (2.0, -1.0, 2.0), "v": (4.0, 1.0, -8.0)}
ANSWER = (-4 / 9, -1 / 9, 8 / 9)
VARIANTS = [{"u": (1.0, 1.0, 1.0)}, {"v": (0.0, 2.0, 5.0)}, {"u": (-2.0, 1.0, 4.0), "v": (1.0, -3.0, 2.0)}]
