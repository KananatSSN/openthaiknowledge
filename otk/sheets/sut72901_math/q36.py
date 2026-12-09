"""ข้อ 36 — พื้นที่สามเหลี่ยม P₁(5, 2, 0), P₂(1, 3, 2), P₃(3, −1, 6): |⟨12, 20, 14⟩|/2 = √185 (the family of sut72895 q18)."""

import math

from otk.sheets.sut72895_math.q18 import check, solve  # noqa: F401

PARAMS = {"p1": (5.0, 2.0, 0.0), "p2": (1.0, 3.0, 2.0), "p3": (3.0, -1.0, 6.0)}
ANSWER = math.sqrt(185)
VARIANTS = [{"p1": (0.0, 0.0, 0.0)}, {"p3": (1.0, 1.0, 1.0)}, {"p2": (3.0, -2.0, 5.0)}]
