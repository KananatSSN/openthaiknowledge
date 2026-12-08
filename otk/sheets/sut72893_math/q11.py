"""ข้อ 11 — รากของ x³ − x² + x − 1 = (x − 1)(x² + 1): (1,) (the family of sut72892_math.q10; its solve and check)."""

import math  # noqa: F401

from otk.sheets.sut72892_math.q10 import check, solve  # noqa: F401

PARAMS = {"coeffs": (1.0, -1.0, 1.0, -1.0)}
ANSWER = (1.0,)
VARIANTS = [{"coeffs": (1.0, -2.0, 1.0, -2.0)}, {"coeffs": (1.0, 3.0, 4.0, 12.0)}, {"coeffs": (1.0, -3.0, 4.0, -12.0)}]
