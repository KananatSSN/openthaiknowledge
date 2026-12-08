"""ข้อ 11 — g₁ + g₂ เมื่อสลับ ∫₀^{2√π}∫_{y/2}^{√π} sin(x²) dx dy: 0 ≤ y ≤ 2x, so g₁ + g₂ = 2x; answer the coefficient 2 (the family of sut73103_math.q03; its solve and check)."""

import math  # noqa: F401

from otk.sheets.sut73103_math.q03 import TOL, check, solve  # noqa: F401

PARAMS = {"m": 2.0, "c": math.pi}
ANSWER = 2.0
VARIANTS = [{"m": 3.0}, {"c": 1.0}, {"m": 0.5, "c": 2.0}]
