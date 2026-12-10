"""ข้อ 12 — a + b = 0 + √π (the family of sut73103_math.q04; its solve and check)."""

import math  # noqa: F401

from otk.sheets.sut73103_math.q04 import TOL, check, solve  # noqa: F401

PARAMS = {"m": 2.0, "c": math.pi}
ANSWER = math.sqrt(math.pi)
VARIANTS = [{"m": 3.0}, {"c": 1.0}, {"c": 2.0}]
