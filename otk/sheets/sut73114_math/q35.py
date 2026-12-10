"""ข้อ 35 — L⁻¹{1/(s² − 4s + 5)} = e^{2x}sin x: (λ, ω, C, S) = (2, 1, 0, 1) (the family of sut73108_math.q19; its solve and check)."""

import math  # noqa: F401

from otk.sheets.sut73108_math.q19 import check, solve  # noqa: F401

PARAMS = {"two_a": -4.0, "b": 5.0}
ANSWER = (2.0, 1.0, 0.0, 1.0)
VARIANTS = [{"b": 8.0}, {"two_a": 2.0}, {"two_a": 0.0, "b": 4.0}]
