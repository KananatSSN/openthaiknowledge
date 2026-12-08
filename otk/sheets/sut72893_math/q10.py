"""ข้อ 10 — ∫₁^∞ 1/(1 + x²) dx = π/4 (the family of sut72892_math.q16; its solve and check)."""

import math  # noqa: F401

from otk.sheets.sut72892_math.q16 import check, solve  # noqa: F401

PARAMS = {"a": 1.0}
ANSWER = math.pi / 4
VARIANTS = [{"a": 0.5}, {"a": math.sqrt(3)}, {"a": 3.0}]
