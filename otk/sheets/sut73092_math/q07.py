"""ข้อ 7 — ∫₀^{ln 3}∫₀^{ln 2} e^{y−x} dx dy = 1 (the family of sut73103_math.q01; its solve and check)."""

import math  # noqa: F401

from otk.sheets.sut73103_math.q01 import check, solve  # noqa: F401

PARAMS = {"a": math.log(3), "b": math.log(2)}
ANSWER = 1.0
VARIANTS = [{"a": 1.0}, {"b": 2.0}, {"a": 0.5, "b": 0.3}]
