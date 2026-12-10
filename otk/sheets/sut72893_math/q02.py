"""ข้อ 2 — ∫_{π/4}^{π/2} cot x dx = −ln sin(π/4) = ln √2 (the family of sut72892_math.q03; its solve and check)."""

import math  # noqa: F401

from otk.sheets.sut72892_math.q03 import check, solve  # noqa: F401

PARAMS = {"a": math.pi / 4}
ANSWER = math.log(math.sqrt(2))
VARIANTS = [{"a": math.pi / 6}, {"a": math.pi / 3}, {"a": 0.4}]
