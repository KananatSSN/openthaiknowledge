"""ข้อ 4 — ∫₀^{1/2} 4ˣ dx = (2 − 1)/ln 4 = 1/(2 ln 2) (the family of sut72892_math.q01; its solve and check)."""

import math  # noqa: F401

from otk.sheets.sut72892_math.q01 import check, solve  # noqa: F401

PARAMS = {"b": 4.0, "c": 2.0}
ANSWER = 1 / (2 * math.log(2))
VARIANTS = [{"c": 4.0}, {"b": 2.0}, {"b": 9.0, "c": 3.0}]
