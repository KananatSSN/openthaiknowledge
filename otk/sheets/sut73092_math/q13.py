"""ข้อ 13 — ∫₀^{2√π}∫_{y/2}^{√π} sin(x²) dx dy = 1 − cos π = 2 (the family of sut73101_math.q01; its solve and check)."""

import math  # noqa: F401

from otk.sheets.sut73101_math.q01 import check, solve  # noqa: F401

PARAMS = {"c": math.pi}
ANSWER = 2.0
VARIANTS = [{"c": 1.0}, {"c": math.pi / 3}, {"c": 2.0}]
