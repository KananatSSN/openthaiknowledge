"""ข้อ 25 — จุดตัดของ L₁: (2, 4, −2) + t⟨3, −1, −2⟩ และ L₂: (3, −1, 2) + s⟨2, −3, 1⟩: (−1, 5, 0) (the family of sut72895_math.q24; its solve and check)."""

import math  # noqa: F401

from otk.sheets.sut72895_math.q24 import TOL, check, solve  # noqa: F401

PARAMS = {"a": (2.0, 4.0, -2.0), "d1": (3.0, -1.0, -2.0), "b": (3.0, -1.0, 2.0), "d2": (2.0, -3.0, 1.0)}
ANSWER = (-1.0, 5.0, 0.0)
VARIANTS = [{"a": (5.0, 3.0, -4.0)}, {"b": (1.0, 2.0, 1.0)}, {"a": (-1.0, 5.0, 0.0), "b": (-1.0, 5.0, 0.0)}]
