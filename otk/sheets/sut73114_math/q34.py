"""ข้อ 34 — L⁻¹{(s + 2)/(s² + 4s + 5)} = e^{−2x}cos x: (λ, ω, C, S) = (−2, 1, 1, 0) (the family of sut73112_math.q20; its solve and check)."""

import math  # noqa: F401

from otk.sheets.sut73112_math.q20 import check, solve  # noqa: F401

PARAMS = {"c": 1.0, "d": 2.0, "a": 2.0, "b": 5.0}
ANSWER = (-2.0, 1.0, 1.0, 0.0)
VARIANTS = [{"d": 0.0}, {"b": 8.0}, {"a": 1.0, "d": 1.0}]
