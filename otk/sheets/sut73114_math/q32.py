"""ข้อ 32 — L{x⁴e^{−x}} = 24/(s + 1)⁵; answer (numerator, expanded denominator) (the family of sut73112_math.q17; its solve and check)."""

import math  # noqa: F401

from otk.sheets.sut73112_math.q17 import TOL, check, solve  # noqa: F401

PARAMS = {"n": 4, "a": -1.0}
ANSWER = ((24.0,), (1.0, 5.0, 10.0, 10.0, 5.0, 1.0))
VARIANTS = [{"n": 2}, {"a": 1.0}, {"n": 3, "a": -2.0}]
