"""ข้อ 20 — ปริมาตรทรงเหลี่ยมด้านขนานจาก ⟨4, −5, 2⟩, ⟨3, 1, 0⟩, ⟨0, 2, −4⟩: |det| = 64 (the family of sut72901_math.q23; its solve and check)."""

import math  # noqa: F401

from otk.sheets.sut72901_math.q23 import TOL, check, solve  # noqa: F401

PARAMS = {"a": (4.0, -5.0, 2.0), "b": (3.0, 1.0, 0.0), "u": (0.0, 2.0, -4.0)}
ANSWER = 64.0
VARIANTS = [{"u": (1.0, 1.0, 1.0)}, {"a": (1.0, 0.0, 0.0)}, {"b": (0.0, 1.0, 2.0)}]
