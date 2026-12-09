"""ข้อ 33 — พื้นที่สามเหลี่ยม P₁(2, 4, 3), P₂(4, 5, 3), P₃(−2, 5, 7): |⟨4, −8, 6⟩|/2 = √29 (the family of sut72895_math.q18; its solve and check)."""

import math  # noqa: F401

from otk.sheets.sut72895_math.q18 import check, solve  # noqa: F401

PARAMS = {"p1": (2.0, 4.0, 3.0), "p2": (4.0, 5.0, 3.0), "p3": (-2.0, 5.0, 7.0)}
ANSWER = math.sqrt(29)
VARIANTS = [{"p1": (0.0, 0.0, 0.0)}, {"p3": (1.0, 1.0, 1.0)}, {"p2": (3.0, -2.0, 5.0)}]
